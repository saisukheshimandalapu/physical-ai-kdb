# Findings report — Submission 2 (the "ingest last" paper)

**Paper:** LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models (arXiv 2510.13626v3).
**Update:** one `kdb ingest kdb/papers/2510.13626.pdf` on the Submission 1 kDB (tag `submission-1`, lake
snapshot 223), giving tag `submission-2`, lake snapshot 230. Model: `deepseek/deepseek-v4.1-flash-1017`.
**Checks after the update:** `okf-validate` 0 errors, 0 warnings; `okf-ground` 0 errors, 0 warnings.
`okf-diff --snapshots 223 230`: 7 logged actions, **0 unlogged changes**, **0 rows removed**.

| table | added | changed | removed |
|---|---|---|---|
| papers | 1 | 0 | 0 |
| models | 4 | 8 | 0 |
| datasets | 3 | 3 | 0 |
| trained_on | 4 | 3 | 0 |
| results | 318 | 0 | 0 |
| contested | 0 | 0 | 0 |
| kdb.media | 2 (the PDF, its annotated copy) | 0 | 0 |

## 1. Pages that changed, and why

Only one file of the kDB changed: `kdb/annotated/2510.13626.pdf`, the highlighted copy of the new
paper, which gained a highlight for every quote and table value the new rows cite. Every ontology
page, every type page, every other paper and every other annotated copy is byte-identical
(`git diff before-libero-plus submission-2`). No row of an earlier paper's results changed.

## 2. Rows that changed, and why

Each change only **appends** what LIBERO-Plus says about an entity that already had a row. Earlier
evidence keeps its position, so references of the form `#evidence/<i>` stay valid.

- **Models gaining evidence from LIBERO-Plus**, because it evaluates them: OpenVLA (+7 evidence, alias
  "OpenVLA (baseline)"), OpenVLA-OFT (+7, alias "OpenVLA-OFTs"), NORA (+6), UniVLA (+6), π0 (+5),
  π0-FAST (+5), Prismatic-7B (+1, as OpenVLA's backbone).
- **Diffusion Policy** (+1 evidence, aliases "+ PT" and "OpenVLA-OFT + PT"): **an error**, see section 5.
- **Datasets:** LIBERO (+3 evidence; alias "original LIBERO benchmark"; collection gains *simulated
  teleoperation*; tasks gain *articulated-object manipulation*, both stated by the new paper),
  Open X-Embodiment (+1), π0 pre-training mixture (+1, alias "mixture dataset").
- **Training links:** OpenVLA → Open X-Embodiment, NORA → Open X-Embodiment, π0 → π0 pre-training
  mixture (pretraining): each +1 evidence, the sentence of LIBERO-Plus that restates it.

## 3. Rows added

- **papers:** LIBERO-Plus.
- **models:** OpenVLA-OFT_w and OpenVLA-OFT_m (the paper's variants of OpenVLA-OFT), RIPT-VLA, WorldVLA.
- **datasets:** LIBERO-Plus, LIBERO-Plus training dataset, generalized training dataset (section 5).
- **trained_on:** OpenVLA-OFT on the LIBERO-Plus training dataset and on the generalized training
  dataset (fine-tuning); OpenVLA-OFT_w and WorldVLA on LIBERO (fine-tuning).
- **results: 318**, one row per table cell, all on the benchmark LIBERO-Plus:
  41 under each of the seven perturbation terms (camera viewpoint, robot initial state, language
  instruction, light conditions, background texture, sensor noise, object layout) and 31 with no
  perturbation (averages, and the original scores of section 5). By model: 31 each for OpenVLA,
  OpenVLA-OFT, OpenVLA-OFT_w, OpenVLA-OFT_m, NORA, UniVLA, WorldVLA, RIPT-VLA, π0 and π0-FAST.

## 4. Claims the new paper contradicts or supersedes

**No row-level contradiction, so no `contested` row was written.** A `contested` row is written only
when two numbers for the same model disagree under the *same* conditions (task, benchmark, suite,
embodiment, perturbation). Every LIBERO-Plus result is measured on the LIBERO-Plus benchmark under a
perturbation term no earlier paper used, so none is comparable to an earlier row, and none was
compared.

**What the paper does supersede is the reading of the earlier LIBERO numbers as robustness.** The
earlier rows stay true under their own conditions, and the new rows sit beside them under theirs:

| model | LIBERO, as reported by the model's own paper | LIBERO-Plus, averaged over perturbations (p. 9) |
|---|---|---|
| OpenVLA | 76.5 (OpenVLA, arXiv 2406.09246) | 15.6 |
| OpenVLA-OFT | 97.1 (OpenVLA-OFT, arXiv 2502.19645) | 69.6 |

LIBERO-Plus re-reports each model's original LIBERO score (p. 3), and those **agree** with the
introducing papers (OpenVLA 76.5, OpenVLA-OFT 97.1), so they confirm the earlier rows rather than
contradict them. Other models drop as well under perturbation: π0 to 53.6, π0-FAST to 61.6, NORA to
39.0, UniVLA to 42.9, WorldVLA to 25.0 (p. 9).

## 5. Errors this update introduced (found by reading the diff)

1. **Original LIBERO scores filed under the wrong conditions.** The ten scores on p. 3 (for example
   `results/2510.13626/p3-c1`, OpenVLA 76.5) are the models' *original* LIBERO scores, but were
   written with benchmark and suite **LIBERO-Plus** and no perturbation. They should be benchmark
   and suite **LIBERO**. Filed correctly they would have matched the earlier rows, again without a
   dispute.
2. **A wrong merge.** The table row "OpenVLA-OFT + PT" (OpenVLA-OFT pretrained on LIBERO-Plus data)
   was matched to Diffusion Policy through the label "+ PT". Diffusion Policy gained two wrong
   aliases and the result `results/2510.13626/p9-c90` (79.5), which belongs to OpenVLA-OFT + PT.
3. **A vague dataset row,** "generalized training dataset", named from the paper's description rather
   than a dataset name.

Each value is still where its row says it is (`okf-ground` passes); the errors are in what the rows
claim *about* the value. A fix would be a logged `UpsertObjects` that corrects the conditions of the
ten rows, removes the two aliases and re-points `p9-c90` at a new OpenVLA-OFT + PT model row. It was
left out so that Submission 2 is exactly one ingest.

## 6. contested rows written

None (section 4).
