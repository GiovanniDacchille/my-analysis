# Labeller tests L1-L3: comparison

Made by `src/03e_compare_label_tests.py` from `data/derived/labels_test/` and the L2 key `t2_key.csv`, read in place from `data/derived/label_tests/`. Pass bars: `plan.md`, section "Labeller tests", fixed 12/01/2026 before any test run.

Rows are matched by `id`, never by row position. Agreements are counted per field, against the bar for that test. A test passes only if all three fields pass.

## Summary

| test | what | rows compared | `type` | `difficulty` | `needs_figure` | result |
|---|---|---|---|---|---|---|
| L1 | same input twice | 20 | 20/20 (100.0%) PASS | 19/20 (95.0%) PASS | 20/20 (100.0%) PASS | PASS |
| L2 | codebook items | 30 | 30/30 (100.0%) PASS | 30/30 (100.0%) PASS | 30/30 (100.0%) PASS | PASS |
| L3 | reversed order | 20 | 20/20 (100.0%) PASS | 18/20 (90.0%) FAIL | 20/20 (100.0%) PASS | FAIL (1 of 3 fields) |

**2 of 3 tests pass.**

## L1: same input twice

`batch_001.csv` labelled in two fresh sessions. Bar: at least 19 of 20 rows agree, for each of `type`, `difficulty` and `needs_figure`.

| side | file | columns |
|---|---|---|
| A | `data/derived/labels_test/t1_run1.csv` | `id`, `type`, `difficulty`, `needs_figure`, `evidence` |
| B | `data/derived/labels_test/t1_run2.csv` | `id`, `type`, `difficulty`, `needs_figure`, `evidence` |

| field | agreements | bar | result |
|---|---|---|---|
| `type` | 20/20 (100.0%) | 19/20 | PASS |
| `difficulty` | 19/20 (95.0%) | 19/20 | PASS |
| `needs_figure` | 20/20 (100.0%) | 19/20 | PASS |

### Disagreements (1), in the row order of `t1_run1.csv`

| id | field | value A | value B |
|---|---|---|---|
| `fa24_q6_g_i` | `difficulty` | advanced | basic |

## L2: codebook items

The 30 dev items, ids replaced by `t2_01` ... `t2_30`, against their labels in `codebook.md` section 4. Bar: at least 27 of 30 rows agree, for each of `type`, `difficulty` and `needs_figure`.

| side | file | columns |
|---|---|---|
| A | `data/derived/labels_test/t2_dev.csv` | `id`, `type`, `difficulty`, `needs_figure`, `evidence` |
| B | `data/derived/label_tests/t2_key.csv` | `id`, `item_id`, `type`, `difficulty`, `needs_figure` |

| field | agreements | bar | result |
|---|---|---|---|
| `type` | 30/30 (100.0%) | 27/30 | PASS |
| `difficulty` | 30/30 (100.0%) | 27/30 | PASS |
| `needs_figure` | 30/30 (100.0%) | 27/30 | PASS |

### Disagreements: none, all 30 rows agree on all three fields

## L3: reversed order

`batch_001.csv` with its rows reversed, against L1 run 1. Bar: at least 19 of 20 rows agree, for each of `type`, `difficulty` and `needs_figure`.

| side | file | columns |
|---|---|---|
| A | `data/derived/labels_test/t3_reversed.csv` | `id`, `type`, `difficulty`, `needs_figure`, `evidence` |
| B | `data/derived/labels_test/t1_run1.csv` | `id`, `type`, `difficulty`, `needs_figure`, `evidence` |

| field | agreements | bar | result |
|---|---|---|---|
| `type` | 20/20 (100.0%) | 19/20 | PASS |
| `difficulty` | 18/20 (90.0%) | 19/20 | FAIL |
| `needs_figure` | 20/20 (100.0%) | 19/20 | PASS |

### Disagreements (2), in the row order of `t3_reversed.csv`

| id | field | value A | value B |
|---|---|---|---|
| `fa23_q9_c` | `difficulty` | advanced | basic |
| `fa24_q6_g_i` | `difficulty` | basic | advanced |

## Input files

| file | rows | sha256 (first 12) |
|---|---|---|
| `data/derived/labels_test/t1_run1.csv` | 20 | `ca81744edc31` |
| `data/derived/labels_test/t1_run2.csv` | 20 | `4470c11d231f` |
| `data/derived/labels_test/t2_dev.csv` | 30 | `6da408ae5899` |
| `data/derived/label_tests/t2_key.csv` | 30 | `9d80bf632245` |
| `data/derived/labels_test/t3_reversed.csv` | 20 | `b2da31d8e129` |

`t2_key.csv` carries no `evidence` column: it is an answer key, not a labeller output.

## How this file was made

`src/03e_compare_label_tests.py` reads the label files with `utf-8-sig`, requires `id`, `type`, `difficulty` and `needs_figure`, rejects any value outside the codebook's allowed sets, matches rows by `id`, and writes this file only when every check passes. No random numbers, no model calls. A label file older than its input is reported on stdout, not here.

## What this file does not tell you

- **L2 is a floor, not an accuracy measure.** The 30 dev items are exactly the rows of `codebook.md` section 4, and the labeller must read the codebook in full, so the key is in front of it. The plan says this; accuracy is T3.
- **L1 measures repeatability, not correctness.** The labeller is pinned to temperature 0 (`plan.md`), so high agreement is expected and a failure would point at the run, not at the definitions.
- **L3 tests order only.** Rows are matched by `id`, so the test asks whether reversing the input changes a label, not whether positions line up.
- **No kappa or F1 here.** Raw agreement on three fields is what the labeller tests fix; Cohen's kappa and F1 against the hand labels are T3 (`src/07_agreement.py`).
- **L4 is not covered.** Skill triggering is checked by hand, in fresh Plan-mode sessions, and has no file here.
