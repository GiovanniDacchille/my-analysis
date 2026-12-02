# Data 100

## Source

- UC Berkeley Data 100 (Fall 2025). Slides from https://ds100.org/fa25/, past exams from https://ds100.org/fa25/resources/. Downloaded by hand on 11/16/2026.
- Files kept exactly as downloaded, with their original names, in `raw/`. Never edited or renamed.

## Raw files (`raw/`)

- `slides/`: 25 lecture PDFs, Fall 2025 (Lec 01 to Lec 25).
- `exams/`: 6 finals with their solutions (Sp23, Fa23, Sp24, Fa24, Sp25, Fa25), 12 PDFs.
- `sources_hashes.csv`: SHA-256 fingerprint of each of the 37 PDFs. Made with PowerShell `Get-FileHash`. In this file the en dash in the names of Lec 07 and Lec 08 shows as "?" (PowerShell encoding), and the paths are the original absolute paths; the hashes themselves are correct.

## Derived files (`derived/`)

- `slides/*.md`, `exams/*.md`: one Markdown file per PDF, made by `src/01_convert.py`. Markers: `## slide N` / `## page N` = PDF page N; `[ANSWER] ... [/ANSWER]` = text printed in red in the solution keys (the correct option or value).
- `lectures.csv`: the lecture table, made by `src/01b_lectures.py`. Columns `lecture_id` (`L01`, `L02`, … in the slide files' sorted order) and `slide_file` (the file name under `derived/slides/`). This is the only definition of a lecture id: the card writer is given the id and the file name by its caller, and `src/03a_merge_cards.py` checks the card files against this table.
- `items.csv`: 303 part-level exam items, made by `src/02_split_items.py`. One row per part label with a point tag, e.g. `(b) [2 Pts]`.
- `dev_items.csv`: 30 items (seed 42) used to draft the codebook.
- `label_batches/batch_001.csv` … `batch_055.csv`: the 779 cards and 303 exam items as one table with columns `id`, `kind` (card / exam_item), `question`, `answer` (card: front → question, back → answer; item: `question_text` → question, `answer_text` → answer), made by `src/03c_make_batches.py`. Sorted by id, then shuffled with seed 46 and cut into 55 batches of 20 rows (last has 2), so each batch mixes cards and exam items. The 4 fa24 items with no answer text are kept with an empty answer.
- `label_tests/`: the inputs for the labeller tests L1-L3, made by `src/03d_make_label_tests.py`. `t1_run1.csv` and `t1_run2.csv` are byte copies of `batch_001.csv` (the same input for two runs), `t3_reversed.csv` is the same 20 rows in reverse order, `t2_dev.csv` is the 30 `dev_items.csv` rows in batch format with `kind=exam_item` and ids `t2_01`…`t2_30`, and `t2_key.csv` (`id`, `item_id`, `type`, `difficulty`, `needs_figure`) holds their labels from `codebook.md` section 4. The labeller may not read `t2_key.csv`.
- `labels_test/`: one labeller output per test input, same file name, columns `id`, `type`, `difficulty`, `needs_figure`, `evidence`. Compared by `src/03e_compare_label_tests.py` into `results/label_tests.md`.
- `shortlist.csv`: `item_id`, `rank`, `card_id`, `score`; for each of the 303 exam items, the 15 cards most similar to it by TF-IDF cosine (item = `question_text` + `answer_text`, card = `front` + `back`), made by `src/03g_shortlist.py`. `score` is in [0, 1]; ties are broken by `card_id`, and an item that shares no term with any card still gets 15 candidates, all scored 0.
- `exam_batches/ebatch_001.csv` … `ebatch_031.csv`: the same shortlist in reading form, columns `item_id`, `question`, `answer`, `rank`, `card_id`, `front`, `back`; one row per item and candidate card, so 15 rows per item, with 10 items per batch in `items.csv` order (last batch 3). The item's question and answer repeat on all 15 rows. This is the examiner's input: it never sees the other 764 cards.
- `exam_tests/`: the inputs for the examiner tests E1-E2, made by `src/03j_make_examiner_tests.py`. `e1_run1.csv` and `e1_run2.csv` are byte copies of `exam_batches/ebatch_001.csv` (the same input for two runs), and `e2_reversed.csv` is the same batch with its 10 items in reverse order, each item keeping its 15 cards in rank order.
- `coverage/ebatch_NNN.csv`: one examiner output per batch, same number as the input, columns `item_id`, `coverage` (full / partial / none), `needs` and `covered` (the counts the level is computed from: `needs` = what the answer needs, `covered` = how many of those a card states; check columns, not coverage rules), `card_ids` (at most 3, `;`-separated, one per covered need, chosen from that item's own 15 cards, empty for none), `evidence` (words copied from the cited cards, or a short reason for none), with one row per exam item. Checked by `src/03i_validate_coverage.py`.
- `coverage_test/`: one examiner output per test input, same file name (`e1_run1.csv`, `e1_run2.csv`, `e2_reversed.csv`), same columns as `coverage/`. Compared by `src/03k_compare_examiner_tests.py` into `results/examiner_tests.md`.
- `card_counts.csv`: the card writer's row count per card file, columns `lecture`, `n_cards`, `reason`; read by `src/03a_merge_cards.py`.

## Hand files (`hand/`)

- `hand_labels_exam.csv`: 120 other items (seed 43) for my hand labels.
- `check_items.csv`: 20 items (seed 44), made by `src/02c_sample_check.py`, drawn from the 153 items in neither of the two samples above. Codebook check set: I label these 20 blind with codebook v0, the model labels the same 20, we compare the disagreements, fix the codebook and freeze v1.
- `check_items_me.csv`: my labels on those 20 check items.
- `hand_labels_cards.csv`: 80 cards (seed 45), made by `src/03b_sample_cards.py`, drawn flat from all 779 in `cards.csv` (no per-lecture quota, so L07 gets 0). The card half of the 200-item hand-label set: I fill in `type`, `difficulty` and `needs_figure` blind with codebook v1, the model labels the same 80, and `src/07_agreement.py` compares the two.
- `hand_labels_cards_me.csv`: my labels on those 80 cards.
- `hand_coverage_cards.csv` (`item_id`, `rank`, `card_id`, `front`, `back`) and `hand_coverage_items.csv` (`item_id`, `question`, `answer`, `coverage`, `card_ids`, `comment`): 30 exam items (seed 48) with their 15 shortlisted cards, made by `src/03h_sample_coverage.py`. I fill in `hand_coverage_items_me.csv` blind with `coverage.md`; the examiner never reads these files.

## Format of the exams

- Points are written as `[n Pts]` next to each part; they add up to each exam's stated total.
- Multiple-choice and True/False answers are marked in red in the solutions; open answers follow "Solution:".
- These are Data 100's settings, not the scripts': `course.json` → `course.exam_format` holds the point tag, the part label, the answer marking and, for courses without points, the 1-point default (see `RUN.md`, "Using it on another course").

## Known problems

- Tables, plots, screenshots and code output are images: lost as text.
- Math is partly garbled (subscripts on the next line, `(cid:N)` codes for symbols such as Σ and √).
- Side-by-side sub-questions are merged on one line (8 fa24 items share an answer block).
- 4 fa24 items have no answer text (combined solution box).
- Slides are from Fall 2025, exams from 2023 to 2025: some exam topics are not in the slides (k-medians, bagging, a climate guest lecture).

## Ontology (what the agents work with)

Questions the agents must answer: which cards does each lecture give; what type and difficulty is each card and exam item; which cards cover each exam item.

Things
- Lecture: one slide deck (25).
- Slide: one page of a lecture.
- Exam: one final (6), with question paper and solution key.
- Item: one scored part of an exam question (303).
- Card: one flashcard (front = question, back = answer), written from one lecture.
- Label: type (recall / compute / code / other-unclear), difficulty (basic / advanced), needs_figure (yes / no), as defined in `codebook.md`.

Links
- Each item belongs to one exam and one question, and has points.
- Each card comes from one lecture and cites at least one slide number.
- Each item and each card has one label.
- Coverage links an exam item to cards: full, partial or none.

Rules
- Raw files are never changed.
- Points of an exam's items add up to its stated total (minus the Honor Code point).
- Labels come only from `codebook.md`; anything else is an error.
- Every number in a write-up comes from a file in `results/`.
