# V2 step 1 plan (approved 12/02/2026)

Written by the Plan-mode session (DeepSeek V4.1 Flash Free) and approved by me with the additions at the end. The Build session stopped at the free cap after two compactions; a new session continues from this file.

## Constants to replace (inventory)

config.json

:3 "total_copies": 1558 → remove; computed.
add course, batches, samples, seeds, bootstrap_reps blocks.
run_all.py

:94 "data/raw/data100/sources_hashes.csv" → f"{cfg['course']['raw_dir']}/sources_hashes.csv".
src/01_convert.py

:41 RAW = ROOT / "data" / "raw" / "data100" → ROOT / cfg["course"]["raw_dir"].
:2, :15 docstrings Data 100 / data/raw/data100 → generic.
:511 "Data 100 PDF -> Markdown" → f"{course['name']} PDF -> Markdown" (stdout only).
src/02_split_items.py

:57 EXAM_ORDER = [...] → cfg["exam_ids"] (items.csv order is filename-sorted, so output is unchanged).
:60-67 EXPECTED_ITEMS → remove; replace check :629 with count == 0.
:68-75 EXPECTED_POINTS → remove; the existing points + honor == stated check at :646 stays.
:76-83 EXPECTED_STATED → remove; add math.isnan(stated) guard (currently NaN silently passes).
:604-605, :654-662 report columns using the removed dicts → drop the “expected” columns (stdout only).
:687 "Honor Code lines: 6 (5 with a point tag, 1 without)" → count from parsed lines.
:487 "Data 100 exams -> part-level items" → course name.
src/02b_sample.py

:39 EXPECTED_TOTAL = 303 → len(rows) of items.csv (check becomes “non-empty”; the real check is dev + hand + unused == total at :137).
:35-38 DEV_SEED/DEV_SIZE/HAND_SEED/HAND_SIZE → config.samples / config.seeds.
:14-15 docstrings.
src/02c_sample_check.py

:46 EXPECTED_TOTAL = 303 → len(rows).
:47 EXPECTED_DEV = 30 → config.samples.dev.
:48 EXPECTED_HAND = 120 → config.samples.hand_exam.
:49 EXPECTED_REMAINING = 153 → EXPECTED_TOTAL - EXPECTED_DEV - EXPECTED_HAND.
:44-45 CHECK_SEED/CHECK_SIZE → config.
src/03_validate.py

:95 EXPECTED_BATCHES = 55 → count batch_*.csv in label_batches/.
:96 EXPECTED_ROWS = 1082 → len(cards.csv) + len(items.csv).
:97 EXPECTED_KIND_ROWS = {"card": 779, "exam_item": 303} → counts from cards.csv / items.csv.
:514 literal 779/303 → derived values.
src/03b_sample_cards.py

:41 EXPECTED_TOTAL = 779 → len(rows).
:39-40 SAMPLE_SEED/SAMPLE_SIZE → config.
src/03c_make_batches.py

:52 EXPECTED_CARDS = 779 → len(card_rows).
:53 EXPECTED_ITEMS = 303 → len(item_rows).
:50-51 SHUFFLE_SEED/BATCH_SIZE → config.
src/03d_make_label_tests.py

:65 EXPECTED_BATCH_ROWS = 20 → config.batches.label_batch_size.
:66 EXPECTED_DEV_ROWS = 30 → config.samples.dev.
src/03e_compare_label_tests.py

:77, :96 "rows": 20 → config.batches.label_batch_size.
:86 "rows": 30 → config.samples.dev.
bars 19/27/19 are plan.md-fixed (see choices).
src/03g_shortlist.py

:68 EXPECTED_CARDS = 779 → len(card_rows).
:69 EXPECTED_ITEMS = 303 → len(item_rows).
:70 TOP_N = 15 → config.batches.top_n.
:71 BATCH_SIZE = 10 → config.batches.exam_batch_size.
:2, :22, :32, :265 docstrings 779/303/4,545.
src/03h_sample_coverage.py

:62 EXPECTED_ITEMS = 303 → len(item_rows).
:63 EXPECTED_CARDS = 779 → len(card_rows).
:59-61 SAMPLE_SEED/SAMPLE_SIZE/TOP_N → config.
:15, :30 docstrings.
src/03i_validate_coverage.py

:102 EXPECTED_BATCHES = 31 → ceil(len(items) / exam_batch_size).
:103 EXPECTED_ITEMS = 303 → len(items.csv).
:104 EXPECTED_CARD_ROWS = EXPECTED_ITEMS * 15 → EXPECTED_ITEMS * top_n.
:105 ITEMS_PER_BATCH = 10 → config.batches.exam_batch_size.
:106 LAST_BATCH = "ebatch_031" → f"ebatch_{EXPECTED_BATCHES:03d}".
:107 LAST_BATCH_ITEMS = 3 → EXPECTED_ITEMS - (EXPECTED_BATCHES-1)*ITEMS_PER_BATCH.
:108 CARDS_PER_ITEM = 15 → config.batches.top_n.
docstrings 303/31/4,545.
src/03j_make_examiner_tests.py

:61 EXPECTED_ITEMS = 10 → count distinct item_id in ebatch_001.csv (or config.batches.exam_batch_size).
:62 CARDS_PER_ITEM = 15 → config.batches.top_n (or count ranks in the file).
src/03k_compare_examiner_tests.py

:73 EXPECTED_ITEMS = 10 → config.batches.exam_batch_size.
bars 9 are plan.md-fixed.
src/04_target_mix.py

:75 ITEMS_EXPECTED = 303 → len(items).
:76 LABEL_ROWS_EXPECTED = 1082 → len(labels).
:78 N_EXAMS = 6 → len(cfg["exam_ids"]).
:121-128 total_copies config validation → compute per_card * len(cards).
src/05_decks.py

:89 CARDS_EXPECTED = 779 → card rows in labels.csv.
:90 LABEL_ROWS_EXPECTED = 1082 → len(labels).
:91 EXAMS_EXPECTED = 6 → len(exam_ids).
:582 total_copies = int(cfg["total_copies"]) → per_card * len(cards).
:601 config cross-check → remove (now tautological) or keep as sanity.
:33, :35-36 docstrings 1558/779.
src/06_score.py

:115 ITEMS_EXPECTED = 303 → len(items).
:116 LABEL_ROWS_EXPECTED = 1082 → len(labels).
:117 CARDS_EXPECTED = 779 → len(cards).
:118 EXAMS_EXPECTED = 6 → len(exam_ids).
:759 total_copies = int(cfg["total_copies"]) → per_card * len(cards).
:917 pos >= 4 and :982 beats >= 95 → derived bars (see choices).
:534, :1125, :1426 messages 779/303 → derived.
src/07_agreement.py

:103 LABEL_ROWS_EXPECTED = 1082 → len(cards) + len(items).
:106-111 HAND_SETS rows 120/80/20 → config samples.
:122 BOOT_SEED = 47 → config; BOOT_REPS = 1000 → config.bootstrap_reps.
src/07b_coverage_agreement.py

:98 COVERAGE_ROWS_EXPECTED = 303 → len(items.csv).
:99 HAND_ROWS_EXPECTED = 30 → config.samples.coverage.
:101-102 BOOT_REPS/BOOT_SEED → config.
:103-104 R4_MIN_AGREE=21, R4_MIN_KAPPA=0.5 → plan-fixed (see choices).
src/08_recompute.py

:33-34 REPORTED_06 → read results/scores.csv (sample=held_out, deck=weighted, rate_set=base, run=headline), rounded to 3 decimals so headline_check.csv stays byte-identical.
:35 REPORTED_06_BEATS = 68 → compute from the placebo rows in scores.csv (6-round means below the weighted mean).
:58 total_copies = cfg["total_copies"] → copies_per_card_unweighted * len(card_cell).
:10, :12, :15 docstrings 6/779/1558.
:163, :166 4/95 bars → same choice as 06.
src/09_sample_rerun.py

:60 EXPECTED_LABEL = 55 → count files in label_batches/.
:61 EXPECTED_EXAM = 31 → count files in exam_batches/.
:62 ROWS_PER_ITEM = 15 → config.batches.top_n.
:57-59 SEED/K_LABEL/K_EXAM → config.
docstrings 55/31/303/15.
src/09b_compare_runs.py

:99 ROWS_PER_ITEM = 15 → config.batches.top_n.
:392-395 label_rows == 1082, item_rows == 303 → counts from the input batch files.
:97 ADVANCED_MIN_STEPS = 3 is codebook design (keep).
src/10_value_summary.py

:190 seed 2026 → config.seeds.card_check (design choice).
No course-specific counts found.
src/11_figures.py

No hardcoded counts; reads scores.csv / decks.
RUN.md

The “Using it on another course” table becomes obsolete; rewrite it to say counts are derived and only config.json’s course block/exam ids change.

## Resolved design
Config (exact shape)

{
  "course": { "name": "Data 100", "raw_dir": "data/raw/data100" },
  "exam_ids": ["sp23", "fa23", "sp24", "fa24", "sp25", "fa25"],
  "copies_per_card_unweighted": 2,
  "memory_rates": { "base": [0.6, 0.3], "high": [0.8, 0.5], "low": [0.4, 0.2] },
  "flat_r": 0.6,
  "placebo_count": 100,
  "placebo_seeds": [1001, ..., 1100],
  "batches": { "label_batch_size": 20, "exam_batch_size": 10, "top_n": 15 },
  "samples": { "dev": 30, "hand_exam": 120, "check": 20, "hand_cards": 80, "coverage": 30, "run2_label": 3, "run2_exam": 3 },
  "seeds": { "dev": 42, "hand_exam": 43, "check": 44, "hand_cards": 45, "shuffle": 46, "bootstrap_labels": 47, "coverage_sample": 48, "bootstrap_coverage": 49, "run2": 50, "card_check": 2026 },
  "bootstrap_reps": 1000
}
total_copies is removed and computed as copies_per_card_unweighted × cards.

Remaining choices (my resolution)

EXAM_ORDER → config.exam_ids. Safe: items.csv is written in filename-sorted order, so only the stdout report order changes.
03_validate expected batches → count batch_*.csv files in label_batches/ (directly catches a missing file).
03j/03k expected items → config.batches.exam_batch_size.
02b/03b expected totals → input-file row count; the disjointness/union checks remain the real lost-row guards.
total_copies → removed from config, computed in 04/05/06/08.
course block → only name + raw_dir now; plan.md's point-tag/answer-format keys are left for V2-B.
RUN.md “Using it on another course” table → rewritten to say counts are derived; no per-course constants.
Honor Code print → drop the literal 6 (5 with a point tag, 1 without) and print a generic “Honor Code lines excluded” (stdout only).
Bars → derived numerically, but the quoted plan text in results/decisions.md and the test reports stays verbatim, so V2-A output is unchanged:
R1 ceil(2/3 × n_exams), R2.b ceil(0.95 × placebo_count)
L1/L3 ceil(0.95 × label_batch_size), L2 ceil(0.9 × dev)
E1/E2 ceil(0.9 × exam_batch_size), R4 ceil(0.7 × coverage_sample)
08 reads scores.csv and rounds 06’s delta_pp to 3 decimals, preserving headline_check.csv byte-for-byte.
Edit order (to protect V2-A)
config.json, run_all.py, 01_convert.py, 02_split_items.py — then run python run_all.py --from-raw to catch path/order mistakes early.
02b, 02c, 03b, 03c, 03d, 03e, 03g, 03h, 03i, 03j, 03k.
03_validate, 07, 07b, 04, 05, 06, 08, 09, 09b, 10.
RUN.md.
Final python run_all.py --from-raw, then git status --porcelain: only src/*.py, config.json, run_all.py, RUN.md may appear; nothing in data/derived/ or results/.
Two risks I will watch during the run
results/headline_check.csv: the 3-decimal rounding is required; without it the diff column changes.
results/*.md and *.csv: only the values may change, never the surrounding wording; any wording edit would fail V2-A.

## Additions at approval (12/02/2026)
1. Bars: plan.md keeps its wording; I add the proportional form myself. Do not edit plan.md.
2. 03_validate: check both the number of files in label_batches/ and ceil(label rows / label_batch_size); stop if they differ.
3. V2-A must cover every changed script. After `uv run python run_all.py --from-raw`, also run, in this order: 03d_make_label_tests, 03e_compare_label_tests, 03j_make_examiner_tests, 03k_compare_examiner_tests, `09_sample_rerun.py --dry-run` (must draw exactly batch_018, batch_032, batch_055, ebatch_012, ebatch_021, ebatch_029), `09b_compare_runs.py --self-test` (must PASS).
4. Then `git status --porcelain`: only src/*.py, config.json, run_all.py and RUN.md may appear. Nothing in data/, results/, runs/, logs/ (except this file) or .opencode/.
5. Found during the run: always use the project interpreter, `uv run python ...` (Python 3.13, pdfplumber 0.11.11). The system Python (3.12, pdfplumber 0.11.6) changes 23 slide files in 01_convert.
