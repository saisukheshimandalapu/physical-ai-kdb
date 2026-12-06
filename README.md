# Physical AI kDB — sm14567

A Pydantic AI agent that compiles 30 vision-language-action (VLA) papers into a grounded
knowledge DB (kDB), and answers questions from that kDB alone. Every row cites the exact sentence
or table cell it comes from, with its page and box, and that evidence is highlighted in an
annotated copy of the PDF.

Solo project, NYU AI course (Fall 2026). Team id: `sm14567`.

## Links

| What | Where |
|---|---|
| Shared Google Drive folder (lake exports of both submissions) | [Drive folder](https://drive.google.com/drive/folders/1qvt9YUi4e5VR5AVN_9qd_-f_OOnTS1Ux?usp=sharing) |
| Demo video | [Demo video](https://drive.google.com/file/d/11kxzLXKdHyIrREZBES0IzYzWR9ljKi0s/view?usp=sharing) (one take, no cuts: ask across papers with --show, a refused question, ask --save, history) |
| Submission 1 (30 papers, no row cites LIBERO-Plus) | tag `submission-1` |
| Submission 2 (after one `ingest` of LIBERO-Plus) | tag `submission-2` |
| Findings report (Submission 2) | [`findings-report.md`](findings-report.md) |
| Stretch write-up: reading a paper longer than the context window | [`docs/long-papers.md`](docs/long-papers.md) |

## Layout

```
kdbagent/        the agent: ingest, ask, the page reader, the ontology terms, the CLI
tests/           offline tests (a scripted model stands in for the server)
kdb/             the kDB bundle: ontology pages, papers/, annotated/ (highlighted copies)
ingest_all.sh    Submission 1: ingest the 30 papers one at a time, committing kdb/ after each
submission2.sh   Submission 2: ingest LIBERO-Plus once, then checks, okf-diff and export
findings_data.py the facts for the findings report, from the lake at two snapshots
kdb.toml         model server and lake settings (no secrets: the key is read from OPENROUTER_API_KEY)
```

The lake (DuckLake) is not in git; its exports are in the Drive folder above.

## Running it

```bash
uv sync
uv run pytest -q                                 # 28 offline tests
./download_papers.sh                             # the 31 papers at their arXiv versions
export OPENROUTER_API_KEY=...                    # never written to a file
uv run kdb lake init --team sm14567
uv run okf-seed kdb
./ingest_all.sh                                  # Submission 1
uv run kdb ask "What success rate does OpenVLA-OFT reach on LIBERO-Long?" --show
uv run kdb ask "What was OpenVLA trained on?" --save
uv run kdb history
./submission2.sh                                 # Submission 2
```

Model: `deepseek/deepseek-v4.1-flash-1017` on OpenRouter (paid, with a credit limit on the key).

## How ingest works

1. **Register** the PDF in the lake's media table (`RegisterMedia`).
2. **Read** each page column by column (`kdbagent/pages.py`). Two-column text and side-by-side
   tables are read one after the other instead of interleaved. Every number on a table row is
   written with an id, such as `94.5⟨71⟩`, and its exact position on the page is kept.
3. **Extract** three pages at a time, six chunks in parallel. The model returns typed facts:
   models, datasets, training links and results. A result names its table cell by id, so its
   bbox is never a guess and a number printed twice on a page is never confused.
4. **Check** every fact before it is written. Each quote must be on its page word for word, each
   result's value must be the number in its cell, and every condition must be an ontology term.
   Mistakes go back to the model; after three tries, what still fails is dropped and logged
   (`ingest-logs/<arxiv-id>.txt`), never written.
5. **Write rows** (`write_rows`). Models and datasets are merged by name and alias with the rows
   earlier papers wrote, so one entity gets one row. Evidence is only ever appended, never
   reordered, so `contested` rows that point at `#evidence/<i>` stay valid. A result row is one
   table cell, with its conditions as term IRIs (task, benchmark, suite, embodiment,
   perturbation). A model seen only in a table still gets a `models` row. Every quote and value is
   highlighted in `annotated/<arxiv-id>.pdf`, and that copy is registered before the rows are
   written with `UpsertObjects` (dry run, then submit).
6. **Contested**: when a new number for the same model under the same conditions disagrees with an
   earlier paper's, both rows stay and a `contested` row points at both.

## How ask works

The ask agent reads rows, never pages, and has no action tools, so it cannot write. Its tools
search papers, models and datasets by name, list results by model and condition (with the paper
each number comes from), list training links and disputes, fetch one row with its evidence, and
run a read-only SELECT. Each sentence of an answer names a row and the indexes of that row's
evidence; a validator sends back a claim on a row that does not exist, an evidence index that does
not exist, or a row the agent never fetched. When the rows do not hold the answer, it says so.

- `--show` cuts each cited region from the annotated PDF with a box around it, and opens it.
- `--save` files the answer as an `analyses` row that drew on the cited rows and reuses their evidence.
- `history` lists every question with its citations, tokens, the kDB commit and the lake snapshot.

## Known limitations

- **Training-data regime is not an ontology term.** A result re-run with little data (such as
  SimpleVLA-RL's one-trajectory SFT) has the same conditions as the original paper's result, so it
  can show up as a `contested` row although the setups differ.
- **Real-robot experiments** without a matching benchmark term are left out rather than written
  with made-up conditions.
- **Training links** whose dataset is described only vaguely ("in-domain demonstrations") are
  skipped, because a dataset row needs a collection method.
