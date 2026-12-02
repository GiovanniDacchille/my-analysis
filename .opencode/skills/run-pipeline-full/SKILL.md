---
name: run-pipeline-full
description: Run the whole study for one course in one session - a new course from a zip of PDFs, or an existing course - through setup questions, then the fixed order of run_all.py --from-raw with the card writer, labeller and examiner one lecture or batch per call, a snapshot check after every stage, restartable attempt folders under courses/<course>/runs/full/, and a progress file in the current attempt
---

# Run pipeline, full mode (v2.4, 12/02/2026)

You run the whole study once, for one course, from the PDFs to the figures. `plan.md`
"Version 2" is the design; this skill is the order of work and the checks. If the two
disagree, stop during setup and ask me. After the setup-done message, do not ask: a
failure is a stop, written in the current attempt's `progress.md` in plain words.

The order below is the order of `run_all.py --from-raw`, read on 12/02/2026. It is not a
new order. The labeller and examiner qualification tests are not called: they qualify the
skills and L2 reads Data 100's `codebook.md` section 4. Run 2 is not part of this mode;
`/run-pipeline` without `full` does run 2.

## State is in files, not in your memory

The run is long and the session will be compacted. Before **every** stage:

1. Read `courses/<course>/runs/full/current_attempt.txt` to get the attempt name.
2. Read that attempt's `progress.md`.
3. The next stage is the first stage after the last completed row in `progress.md`.
   Never decide the next stage from the conversation.
4. After any compaction, re-read this skill and the current attempt's `progress.md`
   before continuing. If the `checking-results` text is no longer in context, re-read
   that too; that is recovery, not reloading it after every stage.

Do not edit, delete or move an older attempt folder. A restart starts a new attempt.

## What you may write

- `courses/<course>/course.json`, only during setup.
- `courses/<course>/runs/full/current_attempt.txt`.
- Anything under the current `courses/<course>/runs/full/attempt_<n>/`: `progress.md`,
  `before.txt`, `after.txt`.

Nothing else. `src/01_convert.py` and the other scripts write `derived/` and `results/`;
the card writer writes `derived/cards/`; the labeller writes `derived/labels/`; the
examiner writes `derived/coverage/`. You do not edit any of those.

## 1. Two ways in

### A. New course: `/run-pipeline full <path to zip> <course name>`

If the command has more than one argument after `full`, the **last** one is the new
course name and everything before it is the zip path. Run:

```text
uv run python src/00_new_course.py --course <course name> --zip "<path to zip>"
```

It creates `courses/<course name>/` with `raw/`, `derived/`, `hand/`, `results/`,
`runs/`, extracts only the PDFs into `raw/`, and refuses if `courses/<course name>/`
already exists. If it refuses, stop and ask me for another name. Never work around the
refusal.

### B. Existing course: `/run-pipeline full <course name>`

Do not run `00_new_course` and do not run the survey. Read
`courses/<course>/course.json` and show it in plain words, with the fields of section 2.3.
Ask with the question tool: **“Is this course.json right?”** Options: “Yes, it is right
(nothing is written)”; “Correct the slides folder”; “Correct the exam list”; “Correct the
part labels or points”; “Correct the answer style”; “Correct something else”.

- **Yes:** write nothing. `course.json` stays byte-identical; do not add
  `card_rule_version` or any other key, and do not run the `02_split_items` test. Go on
  to section 2.5.
- **A correction:** ask for the value, change only that field, show the file again, and
  write it only after I say yes. Then run the `02_split_items` test in section 2.4. The
  `card_rule_version` line in section 2.3 is for new courses only: an existing course's
  cards were written under the rules of their own time.

### Restart shortcut

If `courses/<course>/runs/full/` exists, setup is already done: **skip all of section 2**,
re-read `course.json` and `runs/full/current_attempt.txt`, and go straight to step 0.
To know which hand-label case applies, run `00_check_hand.py --course <course> --summary`
(no question): every file complete → `hand labels: found`; otherwise use the hand-label
choice written in the previous attempt's `progress.md`, and if there is none, stop and ask.
Do not run `00_new_course`, the survey, or the setup questions again. If a zip was named
for a course folder that already exists, do not run `00_new_course`; if this is not a
restart, stop and ask me to use `/run-pipeline full <course name>`.

## 2. Setup (the only place the question tool is used)

### 2.1 Survey a new course

```text
uv run python src/01_convert.py --course <course> --survey
```

This converts every PDF under `raw/` to `derived/survey/` and writes
`results/survey_summary.csv` with one row per PDF: `file`, `pages`, `words`,
`red_words`, `answer_lines`, `solution_lines`, `part_labels`, `point_tags`,
`first_line`. It writes no `sources_hashes.csv` and tags no answers.

Read `results/survey_summary.csv` and the first pages of a few `derived/survey/*.md`
files (one from the slides folder, one question paper, one solutions file). You are
looking for: which folder holds the slides; which PDFs are exam question papers and which
are their solutions; how parts and points are written; whether answers are red or come
after a marker; whether each paper states a total.

### 2.2 Provisional `course.json`

Write a provisional `courses/<course>/course.json` with `course.name`, `course.raw_dir`
(`raw`), `course.slides_dir`, and `course.exams` (question and solution paths relative to
`raw_dir`). This is only so `01_convert` can run; I confirm the final file in 2.3.

### 2.3 After `01_convert` and `01b_lectures`, propose the final file

Run:

```text
uv run python src/01_convert.py --course <course>
uv run python src/01b_lectures.py --course <course>
```

`01_convert` writes `raw/sources_hashes.csv` itself if it is missing, then checks it; if
it exists, it only checks it.

Read the converted files under `derived/slides/` and `derived/exams/`, plus `derived/lectures.csv`. Then show me, in plain words, every field of this proposal:

- **Course name and raw folder.**
- **Slides:** the folder under `raw/`, the number of PDFs, and the lecture ids
  `L01…LNN` with the first and last file names.
- **Exams:** one line per exam: the id I would use, the question PDF, the solutions PDF,
  and the order the rounds would run in. At least 3 exams are required; if there are
  fewer, stop and ask.
- **Part labels:** the proposed regex, with two real examples from the files (for
  example `(a)`, `(i)`).
- **Points:** the proposed point-tag regex, with two real examples (for example
  `[2 Pts]`, `(3 points)`), and the total; or “no points”, with `default_points` 1.
- **Answers:** “red” if the solution PDFs have substantial red text, otherwise “text”
  with the marker I would use (for example `Answer:`), and two examples of what the
  marker looks like.
- **Stated total:** the proposed regex for a line such as “consists of 100 points”, or
  “none”.
- **Exam order:** the order `items.csv` will be written in, and the order of the rounds.
- **Ignored PDFs:** any PDF that is neither a slide nor an exam question/solution (a
  syllabus, a formula sheet); propose it here, or say “none”.
- **Question header:** how a question starts. If the header line carries the point tag
  (Data 100: `1 Title [14 Pts]`), say “default”. Otherwise propose `question_header`, a
  regex whose group 1 is the question number (for example `^\s*(\d{1,2})\.\s+\S` for
  `1. Library callback times`), with two real examples and the number of lines it matches.
- **Page furniture:** lines repeated on every page (a running head, a “Page N / M”
  footer). Propose `page_furniture`, a regex that matches only those lines, with two real
  examples and the number of lines it matches; or “none”.
- **Groups:** `part_label` and `point_tag` must have a named group (`label`, `points`) or
  exactly one group.

For a new course, ask with the question tool: **“Is this course.json right?”** Options: “Yes, write it”;
“Correct the slides folder”; “Correct the exam list”; “Correct the part labels or
points”; “Correct the answer style”; “Correct something else”. If I choose a correction,
ask for the value, update the proposal, and show it again. Write `course.json` only after
I say yes. Include `exam_ids` (the keys in order), `exam_order` (the order above),
`card_rule_version` (`v2.2`), and `ignored_pdfs` only when it is not empty.

### 2.4 Test with `02_split_items`

```text
uv run python src/02_split_items.py --course <course>
```

Show me the printed per-exam table in plain words: exams found, items per exam, points,
honor points, stated totals, and the status. The test passes when every exam has at least
one item and, where the paper states a total, points + honor = the stated total. If it
fails, show the printed reason in plain words and ask again. A correction to the part
label, point tag or stated total re-runs only `02`; a correction to the answer style or
the exam list re-runs `01_convert`, then `02`; a correction to the slides folder re-runs
`01_convert` and `01b_lectures`, then `02`. Repeat until the test passes.

If the test fails and none of the corrections above fixes it, show the printed reason in
plain words and stop. Do not try values of your own in `course.json` to find the cause,
and do not read `src/`: a setting that is missing from the script is a code change, which
is mine to make.

### 2.5 Hand labels: ask once

Run:

```text
uv run python src/00_check_hand.py --course <course> --summary
```

It prints one line per hand file with its row count and how many label cells are filled;
it never prints item text.

- If every file is complete, record `hand labels: found`, skip the question, and go on.
  This is run 3's case and Data 100's case. The sampling stages below are then skipped,
  not redrawn.
- If every file is missing, ask the question below.
- If some are complete and some are missing, show which, and ask: finish the missing
  ones, or run without hand labels. Do not mix a hand-checked set with an unchecked one
  in the final report without saying so.

The question, with the question tool:

> Do you want to hand-label samples? The agents' labels and coverage judgements are only
> trustworthy if they are checked against a person. On the first course the card labels
> looked fine, but they agreed with my hand labels at kappa 0.30, and that changed what
> the headline means: the weighted deck is built on card labels that may be wrong.
> Checking the samples takes about 1–2 hours. **Yes** = I draw the samples, tell you
> exactly which files to fill and how, wait for you, and check them. **No** = the
> agreement stages are skipped and the final report says “model labels not checked
> against a human”.

**If the answer is No:** write `hand labels: no` in the setup notes; the run skips
`02b`, `02c`, `03b`, `03h`, the hand checks, `07` and `07b`, and the final report carries
the exact sentence. Do not draw any sample.

**If the answer is Yes:**

1. Run:
   ```text
   uv run python src/02b_sample.py --course <course> --if-missing
   uv run python src/02c_sample_check.py --course <course> --if-missing
   ```
2. Tell me, without reading the files, exactly this:
   - **Fill** `courses/<course>/hand/hand_labels_exam.csv`: every row needs `type`,
     `difficulty` and `needs_figure`; use `codebook.md` and do not use AI. Change only
     the three label columns.
   - **Copy** `courses/<course>/hand/check_items.csv` to
     `courses/<course>/hand/check_items_me.csv` and fill the same three columns, using
     `codebook.md`.
   - The card sample and the coverage sample can only be drawn after the card writer and
     the shortlist; the run will stop at those two points later (sections 4.10 and 4.18)
     and show you the files. It will not ask a question then.
3. Wait until I say `done`. Then run:
   ```text
   uv run python src/00_check_hand.py --course <course> --stage exam
   ```
   If it fails, show me its counted reason and wait again. If it passes, go on.

### 2.6 Setup done

For No (or hand labels already complete):

> Setup done, the run starts now and needs nothing from you.

For Yes with card/coverage samples still to do:

> Setup done. The run starts now. It will stop twice, for the card sample and the
> coverage sample; it will not ask questions.

After this message, do not use the question tool again.

## 3. Step 0: open the attempt

The first run is `attempt_1`. A restart after a stop or a hand-label pause gets the next
attempt; never delete anything.

1. Read `courses/<course>/runs/full/current_attempt.txt`. If it reads, keep its attempt
   name for reference, but this is a restart.
2. Read the folder `courses/<course>/runs/full/`. Count the directories whose names match
   `attempt_<digits>`; if the folder does not exist, the count is 0. The new number is that
   count + 1. If that folder already exists (only possible if the numbers have gaps), use
   the highest number + 1. The first run has no such folder and uses `attempt_1`.
3. Write `courses/<course>/runs/full/current_attempt.txt` with the attempt name, for
   example `attempt_1` followed by one newline. This creates `runs/full/` if it is new.
   Then run the snapshot below; it creates the attempt folder and `before.txt`.

Then:

```text
uv run python src/00_snapshot.py --write courses/<course>/runs/full/attempt_<n>/before.txt
```

Create that attempt's `progress.md` with its heading and the first row. Put the model the
session shows in that row's `check` column; if it is not 1017, stop and tell me.

## 4. The run: the fixed order

A stage is not finished until it passes the four checks in `checking-results` (exit
code, counts, snapshot, stage result). After every stage run:

```text
uv run python src/00_snapshot.py --write courses/<course>/runs/full/attempt_<n>/after.txt
uv run python src/00_snapshot.py --compare courses/<course>/runs/full/attempt_<n>/before.txt courses/<course>/runs/full/attempt_<n>/after.txt --course <course>
```

The compare must end with `PASS: nothing outside courses/<course>/ changed` and exit 0.
Any changed, added or removed file outside `courses/<course>/` is a stop; write it in
`progress.md` and stop. Files inside the course are counted but are not a failure.

### Counts used below

Read these from the course files, never from this skill:

- `L` = data rows in `derived/lectures.csv`.
- `C` = data rows in `derived/cards.csv`.
- `I` = data rows in `derived/items.csv`.
- `N` = number of exams in `course.json` (the rounds).
- `B` = number of `derived/label_batches/batch_*.csv` files; it must equal
  `ceil((C + I) / label_batch_size)`.
- `E` = number of `derived/exam_batches/ebatch_*.csv` files; it must equal
  `ceil(I / exam_batch_size)`.
- `P` = `placebo_count` in `config.json`.
- `S` = `samples` in `config.json` (or the course override).

### Stage table

| # | stage | command | rows and check |
|---|---|---|---|
| 0 | start | `uv run python src/00_snapshot.py --write courses/<course>/runs/full/attempt_<n>/before.txt` | new attempt created; `before.txt` written |
| 1 | `01_convert` | `uv run python src/01_convert.py --course <course>` | slide PDFs + 2N exam PDFs converted; `conversion_summary.csv` has that many rows; the hash line matches |
| 2 | `01b_lectures` | `uv run python src/01b_lectures.py --course <course>` | `L` rows, `L01…LNN` in sorted order |
| 3 | `02_split_items` | `uv run python src/02_split_items.py --course <course>` | `I` rows; every exam has at least 1 item; points + honor = stated where stated |
| 4 | `02b_sample` (Yes only) | `uv run python src/02b_sample.py --course <course> --if-missing` | found: `S.dev` dev rows and `S.hand_exam` hand rows; ran: the same |
| 5 | `02c_sample_check` (Yes only) | `uv run python src/02c_sample_check.py --course <course> --if-missing` | found: `S.check` rows; ran: the same |
| 6 | hand exam check (Yes only) | `uv run python src/00_check_hand.py --course <course> --stage exam` | `hand_labels_exam.csv` and `check_items_me.csv` filled; if not, wait |
| 7 | card writer, first pass | one call per row of `lectures.csv` (section 5) | one `derived/cards/LNN.csv` per lecture; header exact; 5–30 rows each |
| 8 | card writer, second pass | one call per lecture whose `uncarded_slides` has more than 20 slides (section 5) | one `LNN_extra.csv` per such lecture, or `found`; up to 30 rows |
| 9 | `03a_merge_cards` | `uv run python src/03a_merge_cards.py --course <course>` | `C` rows; card files = lectures + extra; 0 hard problems |
| 10 | `03b_sample_cards` (Yes only) | `uv run python src/03b_sample_cards.py --course <course> --if-missing` | found: `S.hand_cards` blank rows; ran: the same |
| 11 | hand card check (Yes only) | `uv run python src/00_check_hand.py --course <course> --stage cards` | `hand_labels_cards_me.csv` filled and its ids match the sample; if not, wait |
| 12 | `03c_make_batches` | `uv run python src/03c_make_batches.py --course <course>` | `B` files; `C + I` rows; last batch short |
| 13 | labeller tests | none | `found` if `results/label_tests.md` exists, else `skipped`; never call the labeller for a test |
| 14 | labeller | one call per `batch_*.csv` (section 5) | `B` files; `C + I` rows; each batch has its input rows |
| 15 | `03_validate` | `uv run python src/03_validate.py --course <course>` | `C + I` rows in `labels.csv`; 0 hard problems; `B` label files |
| 16 | `07_agreement` (first) | `uv run python src/07_agreement.py --course <course> --if-available` | ran: 12 rows (4 sets × 3 fields); or `SKIP` |
| 17 | `03g_shortlist` | `uv run python src/03g_shortlist.py --course <course>` | `I × top_n` shortlist rows; `E` exam batch files; `exam_batch_size × top_n` rows each, last short |
| 18 | `03h_sample_coverage` (Yes only) | `uv run python src/03h_sample_coverage.py --course <course> --if-missing` | found: `S.coverage` items and `S.coverage × top_n` cards; ran: the same |
| 19 | hand coverage check (Yes only) | `uv run python src/00_check_hand.py --course <course> --stage coverage` | `hand_coverage_items_me.csv` filled and its ids match the sample; if not, wait |
| 20 | examiner tests | none | `found` if `results/examiner_tests.md` exists, else `skipped`; never call the examiner for a test |
| 21 | examiner | one call per `ebatch_*.csv` (section 5) | `E` files; `I` rows; each batch has its input items |
| 22 | `03i_validate_coverage` | `uv run python src/03i_validate_coverage.py --course <course>` | `I` rows in `coverage.csv`; 0 hard problems; `E` coverage files |
| 23 | `07_agreement` (second) | `uv run python src/07_agreement.py --course <course> --if-available` | ran: 12 rows; or `SKIP` |
| 24 | `07b_coverage_agreement` | `uv run python src/07b_coverage_agreement.py --course <course> --if-available` | ran: `S.coverage` rows; or `SKIP` |
| 25 | `04_target_mix` | `uv run python src/04_target_mix.py --course <course>` | `N × 12` rows (8 cells + 4 types per round) |
| 26 | `05_decks` | `uv run python src/05_decks.py --course <course>` | `N` deck files; `C` rows each; `6 + P` columns; every deck totals `copies_per_card_unweighted × C` |
| 27 | `06_score` | `uv run python src/06_score.py --course <course>` | `scores.csv` rows = the product 06 prints; `decisions.md` written |
| 28 | `08_recompute` | `uv run python src/08_recompute.py --course <course>` | prints `08 RESULT: PASS` |
| 29 | `10_value_summary` | `uv run python src/10_value_summary.py --course <course>` | `type_mix.csv` rows = `K × (1 + N)`: one row per type and difficulty value that occurs in `derived/labels.csv` (`K` is at most 4 + 2; a type no card or item carries has no row), for each scope (all, then each exam); read `type_mix.csv` and check every scope has the same `K` rows; `value_summary.md` written |
| 30 | `11_figures` | `uv run python src/11_figures.py --course <course>` | 4 PNG files: `fig1`…`fig4` |

### What "found" means

For an agent stage, read its output before every call:

- Card file: header exactly `card_id,lecture,slides,front,back`; one row per card; 5–30
  rows in a first pass. If it reads and is valid, log `found` and do not call. If it
  reads but is invalid, stop; never overwrite it.
- Label file: header exactly `id,type,difficulty,steps,needs_figure,evidence`; rows equal
  the input batch rows. Valid → `found`; invalid → stop.
- Coverage file: header exactly `item_id,coverage,needs,covered,card_ids,evidence`; rows
  equal the number of distinct `item_id` values in the input. Valid → `found`; invalid
  → stop.

If the file is absent, make the call. If a call reports a failure or leaves no file,
send the same message once more; a second failure is a stop.

If hand labels were already complete at setup, stages 4–6, 10–11 and 18–19 are
`skipped`; do not run the sampling scripts. This keeps run 3's kept hand labels and does
not redraw a sample.

### Second-pass rule

Read `derived/card_counts.csv` after the first pass. If it has an `uncarded_slides`
column, then for each row whose `uncarded_slides` holds more than 20 slide numbers, the
lecture gets a second pass over exactly those slides, unless `LNN_extra.csv` already
exists (`found`). If the column is absent — Data 100's existing file — the rule cannot be
checked from the files; log that, plan no second pass, and treat any existing
`LNN_extra.csv` as `found`. This is the case in V2-A2.

## 5. Agent calls: exact messages, one at a time

Never name two lectures or two batches in one message. Wait for each result before the
next call.

**Card writer, first pass**, for each row of `derived/lectures.csv`:

```text
First pass. Lecture LNN. Slide file: courses/<course>/derived/slides/<slide_file>.
```

**Card writer, second pass**, for each lecture planned in section 4:

```text
Second pass. Lecture LNN. Slide file: courses/<course>/derived/slides/<slide_file>. Slides: 19, 20, 44.
```

**Labeller**, for each `batch_NNN.csv`:

```text
Label courses/<course>/derived/label_batches/batch_NNN.csv. Follow your instructions and the label-items skill. Report as the skill says.
```

**Examiner**, for each `ebatch_NNN.csv`:

```text
Examine courses/<course>/derived/exam_batches/ebatch_NNN.csv. Follow your instructions and the judge-coverage skill. Report as the skill says.
```

These are the same fixed messages as `/label` and `/examine`, with the full path. The
card writer has no command; the two lines above are its fixed messages.

## 6. Stop rules

| when | what you do |
|---|---|
| `00_new_course` refuses | stop; do not work around it |
| I do not confirm `course.json` | wait; do not write it |
| `01`, `01b` or `02` fails after a correction | show the printed reason in plain words and ask again |
| a script exits non-zero | write the printed reason in `progress.md` and stop |
| an agent output exists but is invalid | stop; do not overwrite it |
| an agent call reports a failure or leaves no file | send the same message once more; a second failure is a stop |
| an agent writes outside `courses/<course>/` | the snapshot catches it; stop and name the path |
| the snapshot compare fails | stop; do not restore anything |
| `08` prints anything but `PASS` | stop |
| a hand check fails | show its counted reason and wait; this is not a stop |
| any tool or permission denies you | report it and stop (AGENTS.md rule 7) |
| you want to ask a question after setup | do not; write the reason in `progress.md` and stop |

A stop or a hand-label pause is not the end of the study: when I start the session
again, step 0 opens the next attempt and the run continues. Do not delete the stopped
attempt.

## 7. The attempt's `progress.md`

A table with one row per stage and the columns `stage`, `command`, `rows`, `check`,
`found/ran`: no time column, because you have no clock and the session export has the
times. Stage 0 is the first row; its `check` column also carries the model the session
shows. Use `found` for an agent output you skipped, `ran` for a script or a call,
`skipped` for a stage that does not apply to this course, and `waiting` during a hand
pause.

Then `## Choices plan.md does not fix`, a numbered list of every choice you made that the
plan does not fix, one line each with the stage it belongs to.

Then `## Final`, one short block: the course; new or existing; the attempt folder; the
setup choices; the stages found, ran and skipped; whether 08 said `PASS`; the R1, R2,
R2.b verdicts; R3 and R4 or “not judged”; the four figures; and the exact sentence
**model labels not checked against a human** if there are no hand labels. If the skill
tests were skipped, include the exact sentence **skill tests (L1-L4, E1-E3) not run on
this course**.

Then `## For the student`, copied from section 8 with `<course>` and the numbers filled
in, and the same block at the end of your final message in the chat.

On a stop, add `## Stop` with the reason in plain words, then stop. Do not fix it.

Do not edit `mistakes.md`; if you think a mistake belongs there, propose the text in your
final report.

## 8. For the student: the plain-language block

Write this block with these words. Fill in `<course>`, the numbers and the attempt; for
each verdict, keep only the sentence that matches the verdict in `results/decisions.md`,
`results/agreement.csv` or `results/coverage_agreement.csv`. Do not add your own
interpretation and do not change the wording.

**Where your files are** (all under `courses/<course>/`):

- **Flashcards:** `derived/cards.csv`, one row per card (`card_id`, `lecture`, `slides`,
  `front`, `back`); `C` cards in total. The same cards, one file per lecture, are in
  `derived/cards/LNN.csv`. The CSV can be imported into a flashcard app such as Anki
  (front and back as the two fields).
- **What kind of card or exam question each one is:** `derived/labels.csv`: `type`
  (recall, compute, code, other) and `difficulty` (basic, advanced) for every card and
  every past exam item.
- **Which cards answer which past exam question:** `derived/coverage.csv`: for each exam
  item, `full`, `partial` or `none`, and the cards that cover it. Items marked `none` are
  things the past exams asked that no card covers.
- **The answer to the study question, in words:** `results/decisions.md`.
- **The pictures:** `results/fig1_delta_by_round.png` (weighted deck vs even deck, per
  exam held out), `results/fig2_placebo_means.png` (the weighted deck against random
  decks), `results/fig3_cards_vs_exam_types.png` (what the cards cover vs what the exams
  ask), `results/fig4_score_and_ceiling.png` (expected score and the most the cards could
  reach on each exam).
- **Cards vs exam points by type, and what the exams ask that the slides do not cover:**
  `results/value_summary.md`.
- **What this run did, stage by stage:** `runs/full/<attempt>/progress.md`.

**What the results mean:**

- R1 met: "Spending more study on the kinds of questions past exams asked gave a higher
  expected score on an unseen exam than spreading study evenly over all cards."
- R1 not met: "Spending more study on the kinds of questions past exams asked did **not**
  give a higher expected score on an unseen exam than spreading study evenly over all
  cards (mean difference: <mean Δ> percentage points; higher in <k> of <N> exams)."
- R2.b met: "The past-exam deck also beat at least 95 of 100 decks with random weights,
  so the gain comes from the exam mix, not from just moving study around."
- R2.b not met: "The past-exam deck did no better than most decks with random weights
  (it beat <x> of 100)."
- R2 met: "The direction of this result is the same whether students are assumed to learn
  fast, at a medium pace or slowly."
- R2 not met: "The direction of this result changes with how fast students are assumed to
  learn, so treat it as uncertain."
- R3 PASS / Partial / Fail: "The agents' type and difficulty labels agree with a person's
  labels well / only partly / poorly (kappa: type <κ>, difficulty <κ>); see
  `results/agreement.csv` for cards and exam items separately." If not judged: "The
  agents' labels were not checked against a person."
- R4 PASS / NOT PASS: "The agents' judgement of which cards cover which exam questions
  agrees / does not agree well enough with a person's (<a> of <n> items the same)." If
  not judged: "The coverage judgements were not checked against a person."
- Always: "These are expected scores from a simple memory model, not results from real
  students."
