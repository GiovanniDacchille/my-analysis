# Data

## Source

- UC Berkeley Data 100 (Fall 2025). Slides from https://ds100.org/fa25/, past exams from https://ds100.org/fa25/resources/. Downloaded by hand on 11/16/2026.
- Files kept exactly as downloaded, with their original names, in `data/raw/data100/`. Never edited or renamed.

## Raw files (`data/raw/data100/`)

- `slides/`: 25 lecture PDFs, Fall 2025 (Lec 01 to Lec 25).
- `exams/`: 6 finals with their solutions (Sp23, Fa23, Sp24, Fa24, Sp25, Fa25), 12 PDFs.
- `sources_hashes.csv`: SHA-256 fingerprint of each of the 37 PDFs. Made with PowerShell `Get-FileHash`. In this file the en dash in the names of Lec 07 and Lec 08 shows as "?" (PowerShell encoding); the hashes themselves are correct.

## Derived files (`data/derived/`)

- `slides/*.md`, `exams/*.md`: one Markdown file per PDF, made by `src/01_convert.py`. Markers: `## slide N` / `## page N` = PDF page N; `[ANSWER] ... [/ANSWER]` = text printed in red in the solution keys (the correct option or value).
- `items.csv`: 303 part-level exam items, made by `src/02_split_items.py`. One row per part label with a point tag, e.g. `(b) [2 Pts]`.
- `dev_items.csv`: 30 items (seed 42) used to draft the codebook.
- `hand_labels_exam.csv`: 120 other items (seed 43) for my hand labels.
- `check_items.csv`: 20 items (seed 44), made by `src/02c_sample_check.py`, drawn from the 153 items in neither of the two samples above. Codebook check set: I label these 20 blind with codebook v0, the model labels the same 20, we compare the disagreements, fix the codebook and freeze v1.
- `hand_labels_cards.csv`: 80 cards (seed 45), made by `src/03b_sample_cards.py`, drawn flat from all 779 in `cards.csv` (no per-lecture quota, so L07 gets 0). The card half of the 200-item hand-label set: I fill in `type`, `difficulty` and `needs_figure` blind with codebook v1, the model labels the same 80, and `src/07_agreement.py` compares the two.
- `label_batches/batch_001.csv` … `batch_055.csv`: the 779 cards and 303 exam items as one table with columns `id`, `kind` (card / exam_item), `question`, `answer` (card: front → question, back → answer; item: `question_text` → question, `answer_text` → answer), made by `src/03c_make_batches.py`. Sorted by id, then shuffled with seed 46 and cut into 55 batches of 20 rows (last has 2), so each batch mixes cards and exam items. The 4 fa24 items with no answer text are kept with an empty answer.
- `label_tests/`: the inputs for the labeller tests L1-L3, made by `src/03d_make_label_tests.py`. `t1_run1.csv` and `t1_run2.csv` are byte copies of `batch_001.csv` (the same input for two runs), `t3_reversed.csv` is the same 20 rows in reverse order, `t2_dev.csv` is the 30 `dev_items.csv` rows in batch format with `kind=exam_item` and ids `t2_01`…`t2_30`, and `t2_key.csv` (`id`, `item_id`, `type`, `difficulty`, `needs_figure`) holds their labels from `codebook.md` section 4. The labeller may not read `t2_key.csv`.
- `labels_test/`: one labeller output per test input, same file name, columns `id`, `type`, `difficulty`, `needs_figure`, `evidence`. Compared by `src/03e_compare_label_tests.py` into `results/label_tests.md`.

## Format of the exams

- Points are written as `[n Pts]` next to each part; they add up to each exam's stated total.
- Multiple-choice and True/False answers are marked in red in the solutions; open answers follow "Solution:".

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
