# Examiner tests E1-E2: comparison

Made by `src/03k_compare_examiner_tests.py` from `data/derived/coverage_test/`, with the item order read from `data/derived/exam_tests/`. Pass bars: `plan.md`, section "Examiner", fixed 12/01/2026 before any examiner run.

Items are matched by `item_id`, never by row position. Only the coverage level is graded. `card_ids` overlap is reported per item and carries no verdict.

## Summary

| test | what | items compared | coverage agreement | bar | result | identical card sets | mean Jaccard |
|---|---|---|---|---|---|---|---|
| E1 | same input twice | 10 | 7/10 (70.0%) | 9/10 | FAIL | 6/10 | 0.75 |
| E2 | reversed item order | 10 | 9/10 (90.0%) | 9/10 | PASS | 8/10 | 0.93 |

**1 of 2 tests pass.**

## E1: same input twice

`ebatch_001.csv` judged in two fresh sessions. Bar: at least 9 of 10 items with the same coverage level.

| side | file | columns |
|---|---|---|
| A | `data/derived/coverage_test/e1_run1.csv` | `item_id`, `coverage`, `card_ids`, `evidence` |
| B | `data/derived/coverage_test/e1_run2.csv` | `item_id`, `coverage`, `card_ids`, `evidence` |

Coverage agreement: 7/10 (70.0%) — FAIL (bar 9 of 10).

### Level disagreements (3), in the item order of `e1_run1.csv`

| item_id | level A | level B |
|---|---|---|
| `sp24_q1_a` | partial | none |
| `sp24_q1_e` | full | partial |
| `sp24_q1_g` | full | partial |

### Card ids, reported and not graded

| item_id | card_ids A | card_ids B | identical set | Jaccard |
|---|---|---|---|---|
| `sp24_q1_a` | L05_C29 | — | no | 0.00 |
| `sp24_q1_b` | L07_C07;L05_C12 | L07_C07;L05_C12 | yes | 1.00 |
| `sp24_q1_c` | L07_C29;L07_C28 | L07_C29;L07_C28 | yes | 1.00 |
| `sp24_q1_d` | L06_C23 | L06_C23;L06_C24 | no | 0.50 |
| `sp24_q1_e` | L21_C22;L21_C18;L21_C24 | L21_C22 | no | 0.33 |
| `sp24_q1_f` | L04_C25;L04_C16 | L04_C25;L04_C16 | yes | 1.00 |
| `sp24_q1_g` | L03_C11;L03_C28 | L03_C28;L03_C11 | yes | 1.00 |
| `sp24_q2_a` | L14_C14;L15_C13 | L15_C13;L14_C14 | yes | 1.00 |
| `sp24_q2_b` | L22_C24;L14_C23;L15_C08 | L22_C24;L14_C23 | no | 0.67 |
| `sp24_q3_a` | — | — | yes | 1.00 |

Identical card sets on 6 of 10 items; mean Jaccard 0.75. Two empty sets (both `none`) count as identical.

## E2: reversed item order

`ebatch_001.csv` with its 10 items reversed, against E1 run 1. Bar: at least 9 of 10 items with the same coverage level.

| side | file | columns |
|---|---|---|
| A | `data/derived/coverage_test/e2_reversed.csv` | `item_id`, `coverage`, `card_ids`, `evidence` |
| B | `data/derived/coverage_test/e1_run1.csv` | `item_id`, `coverage`, `card_ids`, `evidence` |

Coverage agreement: 9/10 (90.0%) — PASS (bar 9 of 10).

### Level disagreements (1), in the item order of `e2_reversed.csv`

| item_id | level A | level B |
|---|---|---|
| `sp24_q1_e` | partial | full |

### Card ids, reported and not graded

| item_id | card_ids A | card_ids B | identical set | Jaccard |
|---|---|---|---|---|
| `sp24_q3_a` | — | — | yes | 1.00 |
| `sp24_q2_b` | L22_C24;L14_C23 | L22_C24;L14_C23;L15_C08 | no | 0.67 |
| `sp24_q2_a` | L14_C14;L15_C13 | L14_C14;L15_C13 | yes | 1.00 |
| `sp24_q1_g` | L03_C28;L03_C11 | L03_C11;L03_C28 | yes | 1.00 |
| `sp24_q1_f` | L04_C25;L04_C16 | L04_C25;L04_C16 | yes | 1.00 |
| `sp24_q1_e` | L21_C22;L21_C18 | L21_C22;L21_C18;L21_C24 | no | 0.67 |
| `sp24_q1_d` | L06_C23 | L06_C23 | yes | 1.00 |
| `sp24_q1_c` | L07_C29;L07_C28 | L07_C29;L07_C28 | yes | 1.00 |
| `sp24_q1_b` | L07_C07;L05_C12 | L07_C07;L05_C12 | yes | 1.00 |
| `sp24_q1_a` | L05_C29 | L05_C29 | yes | 1.00 |

Identical card sets on 8 of 10 items; mean Jaccard 0.93. Two empty sets (both `none`) count as identical.

## Input and output files

| file | rows | sha256 (first 12) |
|---|---|---|
| `data/derived/coverage_test/e1_run1.csv` | 10 | `d6d3cac8f450` |
| `data/derived/coverage_test/e1_run2.csv` | 10 | `0afbffa6a3f1` |
| `data/derived/coverage_test/e2_reversed.csv` | 10 | `bce8d97a39e8` |
| `data/derived/coverage_test/e1_run1.csv` | 10 | `d6d3cac8f450` |

## The test inputs

`src/03j_make_examiner_tests.py` builds `exam_tests/` from `exam_batches/ebatch_001.csv`: two byte copies for E1, and the same batch with its 10 item blocks reversed for E2 (each item keeps its 15 cards in rank order). This script re-reads those inputs and confirms the order:

| file | item order |
|---|---|
| `e1_run1.csv` | `sp24_q1_a`, `sp24_q1_b`, `sp24_q1_c`, `sp24_q1_d`, `sp24_q1_e`, `sp24_q1_f`, `sp24_q1_g`, `sp24_q2_a`, `sp24_q2_b`, `sp24_q3_a` |
| `e2_reversed.csv` | `sp24_q3_a`, `sp24_q2_b`, `sp24_q2_a`, `sp24_q1_g`, `sp24_q1_f`, `sp24_q1_e`, `sp24_q1_d`, `sp24_q1_c`, `sp24_q1_b`, `sp24_q1_a` |

## How this file was made

`src/03k_compare_examiner_tests.py` reads the coverage files with `csv.reader` and `utf-8-sig`, requires the header `item_id,coverage,card_ids,evidence` and exactly 4 fields on every row, rejects any coverage value outside `full`, `partial`, `none`, requires each file to hold the 10 items of `ebatch_001.csv`, matches rows by `item_id`, and writes this file only when every check passes. No random numbers, no model calls. A coverage file older than its test input is reported on stdout, not here.

## What this file does not tell you

- **E1 measures repeatability, not correctness.** The examiner is pinned to temperature 0 (`plan.md`), so high agreement is expected and a failure would point at the run, not at the coverage rules.
- **E2 tests item order only.** Items are matched by `item_id`, so the test asks whether reversing the batch changes a level, not whether positions line up.
- **`card_ids` are not graded.** The plan fixes the bar on the coverage level. Whether each id is inside the item's shortlist is a hard check in `src/03i_validate_coverage.py`; whether the cited cards are the best ones is not checked anywhere.
- **Only the 15 shortlisted cards are in reach.** An item whose right card is not in its shortlist counts as not covered by every run alike; `plan.md` reports that limit.
- **E3 is not covered.** Skill triggering is checked by hand, in fresh Plan-mode sessions, and has no file here.
- **Nothing here compares the examiner with my hand judgements.** That is R4, on the 30 blind items in `data/derived/hand_coverage_items_me.csv`, a later script.
