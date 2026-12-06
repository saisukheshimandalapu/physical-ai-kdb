# Reading a paper longer than the context window

The library's papers run 25–35k tokens, and the model's context is 32k tokens. `kdb ingest` therefore
never shows the model a whole paper. This note says how a paper is cut, what is kept from one piece
to the next, and how a new paper's numbers are checked against rows the model never sees.

## How a paper is cut

`chunks()` in `kdbagent/ingest.py` cuts a paper into runs of up to three pages. A run is shortened
when its prompt would pass the budget: 75% of the context (the share `kdb_tools.guard` allows) minus
a reserve of 4,000 tokens for the instructions, the output schema, tool calls and retries, minus the
header described below. A single page too long on its own is cut at the budget, and the prompt says
so, instead of being silently truncated by the server. `guard.check` runs on every prompt before it
is sent.

Pages are cut at page boundaries, never mid-page, because evidence is located by page: a quote or a
table cell must be on the page the fact names.

## What is kept between chunks

Chunks are independent: the six that run at once share nothing at run time. What carries the
paper's context into each of them is a header, the same for every chunk of the paper:

- the paper's full title and arXiv id, so that "Ours" in a table can be resolved to the model the
  paper presents, even in an appendix chunk that never names it;
- the names of every model and dataset already in the lake, so that a chunk uses "OpenVLA" rather
  than "the OpenVLA baseline", and the paper's facts join the rows earlier papers wrote;
- the ontology words the facts may use, for tasks, benchmarks, embodiments, perturbations,
  collection methods and training roles.

Each chunk's facts are kept in memory as typed objects until the whole paper is read. Then
`write_rows` merges them all at once: two chunks that name the same model ("π0" on page 2, "pi0" on
page 14, or a name and its alias) become one entity, matched on normalized names and aliases (and,
for training links, on looser names without words such as "dataset" or text in brackets). The
table-cell registry (every tagged number with its position) is built for the whole paper before any
chunk is read, so a result fact from any chunk can be located exactly.

Nothing is written to the lake while the paper is being read. A paper whose chunks partly fail
still writes what the other chunks found, and the failures are logged; a re-ingest only adds.

## How contradictions with rows the model never sees are found

The model is never asked to compare a new number with an earlier paper's: it cannot see those rows,
and loading them would not fit the context. The comparison happens in code, in `contested()`, when
the paper's rows are written. Every new result is compared with every stored result for the same
model under the same conditions (task, benchmark, suite, embodiment, perturbation) and the same
metric. When the values differ, both rows stay and a `contested` row points at both, citing
`#evidence/0` of each. Because conditions are ontology terms rather than free text, two papers
that both report LIBERO-Long are compared, while LIBERO-Plus's perturbed results carry a perturbation
term and are a different condition, so a robustness number is never mistaken for a dispute.

## What this misses

- A sentence or table split across two chunks (a table that starts at the foot of page 6 and
  continues on page 7, when the chunk boundary falls between them) is read as two halves.
- A claim that needs two distant pages together ("the model of Section 3, evaluated in Table 9")
  depends on the header's paper title to connect them.
- Conditions that are not ontology terms, such as the amount of training data, cannot separate
  results, so a low-data re-run of a model can look like a dispute with the original paper.
