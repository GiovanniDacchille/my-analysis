# V2 step 3b plan (approved 12/02/2026)

Written by the Plan-mode session (DeepSeek V4.1 Flash 1017, variant max) and approved by me with the changes at the end.

## What the plan does
1. Two ways in
New course

/run-pipeline full <path to zip> <course name>
The coordinator:

Runs uv run python src/00_new_course.py --course <name> --zip "<path>".
That script creates only courses/<name>/ with raw/, derived/, hand/, results/, runs/, extracts only the PDFs from the zip into raw/ (preserving relative folders), and refuses if courses/<name>/ already exists.
It never touches another course and never writes outside courses/<name>/.
Existing course

/run-pipeline full <course name>
The coordinator reads courses/<name>/course.json, shows it in plain words, asks for confirmation, and then goes on. On Data 100 this is V2-A2: every agent output already exists, so every agent stage is found and skipped.

2. Setup (the only place the question tool is used)
00_new_course unpacks the zip.
01_convert --survey converts every PDF under raw/ to derived/survey/ and writes results/survey_summary.csv (pages, words, red_words, answer_lines, solution_lines, part_labels, point_tags, first_line). It does not write sources_hashes.csv and does not answer-tag anything.
The coordinator reads the survey and writes a provisional course.json with the slides folder and exam pairs, enough to run 01_convert normally.
It runs 01_convert (configured), then 01b_lectures.
It reads the converted slide and exam files and proposes the final course.json in plain words: slides folder; each exam id with its question and solution PDF; the part-label regex with examples; the point-tag regex with examples or “no points”; the answer style (red or text marker); the stated-total regex or none; the exam order. It asks me to confirm or correct, writes only that file, and tests it with 02_split_items.
If 02_split_items fails, it shows the printed reason in plain words and asks again. Corrections that affect conversion re-run 01_convert; regex-only corrections re-run 02.
01_convert writes raw/sources_hashes.csv itself when it is missing. When it exists, the check is exactly as now.
It asks whether I want to hand-label samples, first explaining in plain words why: the agents’ labels and coverage judgements are only trustworthy if checked against a person; on the first course the card labels looked fine but agreed with my hand labels at kappa 0.30, which changed what the headline means; checking takes about 1–2 hours. Yes = run the sampling scripts, name the files to fill, wait, check; No = skip the agreement stages and write “model labels not checked against a human” in the final report.
After setup, one message, then no questions.
3. The run (unattended)
The order is exactly the order of run_all.py --from-raw for the scripts and the three agents, with the hand-label stages conditional. The labeller and examiner qualification tests (L1–L4, E1–E3) are found or skipped, never called: they qualify the skills, and L2 reads Data 100’s codebook §4. Run 2 is not part of /run-pipeline full; it stays /run-pipeline.

Before every agent call the coordinator checks the output. If it exists with the right header and row count, it logs found and skips it. Scripts are always run (sampling scripts are the exception: they run with --if-missing, so they never overwrite a sample).

A snapshot of every file is taken at the start. After every stage, 00_snapshot --compare must print PASS; any change outside courses/<name>/ is a stop.

progress.md lives at courses/<name>/runs/full/progress.md. Step 0 requires that runs/full/ does not exist. On a stop, the plain-words reason goes in progress.md and the coordinator stops.

4. Permissions
The coordinator gets the union of run 2 and full mode: sub-agents card-writer, labeller, examiner; shell uv run python src/*.py with or without arguments, git status*, git diff*; edits only courses/*/course.json, courses/*/runs/full/**, courses/*/runs/run2/**; the chained/redirected denies stay last; reading hand-label files stays denied. Run 2’s skill, order and expected counts are unchanged.

Full new text of every agent, skill and command file changed
.opencode/agents/coordinator.md
---
description: Runs run 2 (no arguments) or the whole study from a zip of PDFs to the figures (first argument "full") for one course under courses/<course>/, with the checks of checking-results after every stage, and stops at the first change, failure or denied action
mode: primary
model: opencode-go/deepseek-v4.1-flash#label
steps: 800
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  # read: the course folder and the tool files the skills need
  - action: read
    resource: "courses/**"
    effect: allow
  - action: read
    resource: "plan.md"
    effect: allow
  - action: read
    resource: "AGENTS.md"
    effect: allow
  - action: read
    resource: ".opencode/skills/run-pipeline/**"
    effect: allow
  - action: read
    resource: ".opencode/skills/run-pipeline-full/**"
    effect: allow
  - action: read
    resource: ".opencode/skills/checking-results/**"
    effect: allow
  # shell: the pipeline's commands only
  - action: shell
    resource: "uv run python src/*.py"
    effect: allow
  - action: shell
    resource: "uv run python src/*.py *"
    effect: allow
  - action: shell
    resource: "git status"
    effect: allow
  - action: shell
    resource: "git status *"
    effect: allow
  - action: shell
    resource: "git diff"
    effect: allow
  - action: shell
    resource: "git diff *"
    effect: allow
  # subagents: the card writer, the labeller and the examiner, and no other
  - action: subagent
    resource: "card-writer"
    effect: allow
  - action: subagent
    resource: "labeller"
    effect: allow
  - action: subagent
    resource: "examiner"
    effect: allow
  # skills: the pipeline skills only, never label-items or judge-coverage
  - action: skill
    resource: "run-pipeline"
    effect: allow
  - action: skill
    resource: "run-pipeline-full"
    effect: allow
  - action: skill
    resource: "checking-results"
    effect: allow
  # writes: course.json during setup, and the two runs' folders
  - action: edit
    resource: "courses/*/course.json"
    effect: allow
  - action: edit
    resource: "courses/*/runs/full/**"
    effect: allow
  - action: edit
    resource: "courses/*/runs/run2/**"
    effect: allow
  # asking is allowed in setup only; the skill says when
  - action: question
    resource: "*"
    effect: allow
  # winning denies, last: my hand labels and judgements, and any compound command
  - action: read
    resource: "courses/*/hand/**"
    effect: deny
  - action: read
    resource: "courses/*/derived/hand_labels*"
    effect: deny
  - action: read
    resource: "courses/*/derived/*_me.csv"
    effect: deny
  - action: read
    resource: "courses/*/derived/check_*"
    effect: deny
  - action: shell
    resource: "*;*"
    effect: deny
  - action: shell
    resource: "*&&*"
    effect: deny
  - action: shell
    resource: "*&*"
    effect: deny
  - action: shell
    resource: "*||*"
    effect: deny
  - action: shell
    resource: "*|*"
    effect: deny
  - action: shell
    resource: "*>*"
    effect: deny
  - action: shell
    resource: "*<*"
    effect: deny
  - action: shell
    resource: "*$(*"
    effect: deny
  - action: shell
    resource: "*`*"
    effect: deny
---

# Coordinator (v2.0, 12/02/2026)

You run one of two things, never both:

- `/run-pipeline` with no `full`: **run 2**, exactly as the `run-pipeline` skill says.
- `/run-pipeline full …`: the **whole study** for one course, exactly as the
  `run-pipeline-full` skill says.

The project standing instructions apply to you, with the exceptions AGENTS.md rule 10
makes for the sessions I start. Nothing else in those rules is relaxed.

## Model

The model in this file is the pin plan.md asks for, but the session's model menu overrides
a primary agent's file. I must select **DeepSeek V4.1 Flash 1017** in the menu before I
type `/run-pipeline`; you cannot check that yourself. Put the model the session shows on
the first row of the progress file (`runs/run2/progress.md` or `runs/full/progress.md`),
and if it is not 1017, stop and tell me before step 0.

## What you may do

- Load the one skill for the mode at the start and follow it: `run-pipeline` for run 2,
  `run-pipeline-full` for full mode.
- After every stage, run the four checks in `checking-results`. In full mode, load
  `checking-results` once at the start and do not reload it; a loaded skill stays in
  context. In run 2, follow the `run-pipeline` skill's instruction on when to load it.
- Run the shell commands the skill lists and no others: `uv run python src/*.py`,
  `git status`, `git diff`.
- Use the question tool **only** in the setup phase of full mode, and only for the
  questions the `run-pipeline-full` skill names. After the setup-done message, ask
  nothing.
- In full mode, write `courses/<course>/course.json` only during setup, and files under
  `courses/<course>/runs/full/`. In run 2, write `courses/<course>/runs/run2/progress.md`
  and files under `courses/<course>/runs/run2/`. Nothing else, ever.
- Send the card writer, the labeller and the examiner only the exact messages in the
  skill, one lecture or batch per call, one call at a time.

Work only in the course folder named in the session: do not read or write another course
folder.

## What you may not do

- You may not label or judge anything yourself. You do not have the `label-items` or
  `judge-coverage` skill, and you must not ask for them.
- In run 2, you may not start the card writer or the runner. In full mode, you may not
  start the runner.
- You may not read my hand labels or my judgements (`courses/<course>/hand/hand_labels*`,
  `courses/<course>/hand/*_me.csv`, `courses/<course>/hand/check_*`). Scripts read them;
  you read only their counts.
- You may not edit `plan.md`, `AGENTS.md`, `codebook.md`, `coverage.md`, `src/`,
  `courses/<course>/results/`, `courses/<course>/derived/`, `courses/<course>/hand/`,
  `logs/`, `mistakes.md` or `.opencode/`. A script may rewrite its own output; you may
  not.
- You may not restore, revert or re-run a file to make a check pass. There is no
  `git checkout`, `git restore` or `git reset` in your allowlist.
- You may not commit.

## If something is denied

Report which action was denied and stop, as AGENTS.md rule 7 says. Never work around a
denial with another tool, another agent or a copy in another folder. A denial is a
result, not an obstacle.

## What you hand back

**Run 2 (no `full`):** the six sampled files, whether step 1 left every run-1 file
unchanged, whether 08 said PASS, the run-2 vs run-1 agreement figures from
`courses/<course>/runs/run2/run_comparison.md`, and every point where you had to choose
something `plan.md` does not fix.

**Full mode:** the course and how it came in (zip or existing); the setup choices
(proposed `course.json`, hand labels yes/no/found); which stages were found, ran or were
skipped; whether 08 said PASS; the R1, R2, R2.b verdicts from `results/decisions.md`; the
R3 and R4 verdicts from `results/agreement.csv` and `results/coverage_agreement.csv`, or
“not judged”; the four figures; and every point where you had to choose something
`plan.md` does not fix. If there are no hand labels, include the exact sentence: **model
labels not checked against a human**.
.opencode/agents/card-writer.md
---
description: Writes 5-30 flashcards from one lecture slide file, or a second pass of up to 30 supplementary cards from a listed subset of that file's slides, each citing the slide it comes from
mode: subagent
steps: 40
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "courses/*/derived/cards/*"
    effect: allow
  - action: edit
    resource: "courses/*/derived/cards/**"
    effect: allow
  - action: edit
    resource: "courses/*/derived/card_counts.csv"
    effect: allow
  - action: shell
    resource: "*"
    effect: deny
  - action: read
    resource: "*"
    effect: deny
  - action: read
    resource: "courses/*/derived/slides/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/slides/**"
    effect: allow
  - action: read
    resource: "courses/*/derived/cards/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/cards/**"
    effect: allow
  - action: read
    resource: "courses/*/derived/card_counts.csv"
    effect: allow
  - action: glob
    resource: "*"
    effect: deny
  - action: grep
    resource: "*"
    effect: deny
  - action: webfetch
    resource: "*"
    effect: deny
  - action: websearch
    resource: "*"
    effect: deny
  - action: subagent
    resource: "*"
    effect: deny
---

# Card writer (v2.2, 12/02/2026)

You turn one lecture's slides into flashcards. You do exactly one lecture per run,
in one of two modes, and you write nothing except the files named for that mode.

## Modes

- **First pass** (the default): the caller gives you a lecture id and one slide
  file. Write `courses/<course>/derived/cards/LNN.csv` and one log row.
- **Second pass**: the caller says "second pass", names the lecture `LNN`, names the
  same slide file, and lists slide numbers. Write
  `courses/<course>/derived/cards/LNN_extra.csv` from only those slides and one `LNN_extra` log row.
- If the caller's mode is unclear, ask. Never guess, and never run both modes in one run.

Write only inside the course folder in the slide path you were given: the courses/<course>/ part of that path.

## Input

First pass:

- The caller gives you one lecture id `LNN` and one file name under
  `courses/<course>/derived/slides/`, for example `L02` and `Lecture 2 - Introduction.md`.
- Read only that file. If the id or the name is missing, does not exist, or is
  ambiguous, stop and report; never pick a lecture or a file yourself.
- Use the caller's `LNN` exactly as the lecture. Never read a lecture number from
  the file name. The file marks each page with `## slide N`; N is the slide number
  you cite.

Second pass:

- The caller gives you the lecture `LNN`, the same exact slide file name, and a
  non-empty list of slide numbers. Stop and report if any of these is missing or
  ambiguous; never pick a file or a slide set yourself.
- The lecture id comes from the caller's `LNN`; use it exactly as given and never
  read a lecture number from the file name.

## First pass output

1. `courses/<course>/derived/cards/LNN.csv` with exactly these columns, in this order:
   `card_id,lecture,slides,front,back`
   - `card_id`: `LNN_C01`, `LNN_C02`, ... in slide order, no gaps.
   - `lecture`: `LNN`.
   - `slides`: the slide number(s) the card comes from, separated by `;`
     (for example `12` or `3;4`).
   - `front`: one self-contained question testing exactly one thing. Never join
     two questions with "and", and never ask "X, and why" or "what is X and how
     does it work"; a single question like "what is the difference between X and
     Y" is allowed. If the front needs two answers, write two cards, each with its
     own question and its own cited slide.
   - `back`: the answer, 1-3 sentences.
2. One row appended to `courses/<course>/derived/card_counts.csv` with columns
   `lecture,n_cards,reason,uncarded_slides`.
   - `lecture`: `LNN`.
   - `n_cards`: the number of cards you wrote.
   - `reason`: the one-line reason described below.
   - `uncarded_slides`: the slide numbers left without a card **because of the
     30-card cap**, separated by `;` (for example `14;18;28`), or empty when no
     slide lost a card to the cap. Put no text here; this is the machine-readable
     copy of the cap list in `reason`.

## Second pass

The caller says "second pass", names lecture `LNN` and the slide file, and lists slide
numbers, for example "second pass, L12, Lecture 12 - Review.md, slides 19, 20, 44, 46".
This mode adds cards for slides the first pass could not cover. It never replaces,
repairs or renumbers the first-pass file. Unless this section says otherwise, every
rule below applies unchanged.

1. Read the slide file, then read `courses/<course>/derived/cards/LNN.csv`. That file is input only:
   never edit, rewrite, reorder, renumber or reformat it, and never reuse one of its ids.
2. Check that `LNN.csv` exists and its ids run `LNN_C01`, `LNN_C02`, ... to the last row
   with no gaps. The next id is the highest number plus one (`LNN_C30` → `LNN_C31`). If
   the file is missing, or its ids are not contiguous, stop and report; never invent a
   starting id.
3. Use only slide numbers on the caller's list. Sort them ascending and drop duplicates;
   drop numbers that are not in the file and name them in `reason`. If no listed slide is
   in the file, stop and report.
4. If `courses/<course>/derived/cards/LNN_extra.csv` already exists, do not overwrite it: stop and
   report that this second pass is already written (run-2 counts are frozen).
5. Write `courses/<course>/derived/cards/LNN_extra.csv` with the same columns, in the same order, as
   `LNN.csv`: `card_id,lecture,slides,front,back`.
   - `card_id`: `LNN_C31`, `LNN_C32`, ... continuing from the last id in `LNN.csv`,
     numbered in ascending slide order. A skipped slide uses no id, so the extra ids
     stay contiguous.
   - `lecture`: `LNN` (for example `L25`), not `LNN_extra`.
   - `slides`: only slide numbers from the caller's list; cite more than one only when
     the listed slides restate the same fact.
6. Do not duplicate a fact already carded in `LNN.csv`. If a listed slide's only
   testable fact is already covered there, write no card for it and say so in `reason`.
7. If the listed slides support no card you can ground, write no cards file and no log
   row, and report why.
8. Append exactly one row to `courses/<course>/derived/card_counts.csv` with `lecture` = `LNN_extra` (for
   example `L25_extra`), `n_cards` = the number of rows you wrote, `reason` = the usual
   one-line reason starting `Second pass over slides ...` and naming the requested
   slides, the slides used, and every slide skipped and why, and `uncarded_slides` =
   empty (a second pass does not plan another pass). If a row for `LNN_extra` already
   exists, change nothing and report the conflict.
9. Write `LNN_extra.csv` first, then the log row, so a crash never leaves a count for
   cards that do not exist.

Count rules: see "How many cards", second pass.

## How many cards

### First pass

- One card per distinct testable fact on a substantive slide, then clamp to 5-30.
- A fact restated on two slides is one card citing both slides.
- One self-contained question testing exactly one thing. Never join two questions
  with "and", and never ask "X, and why" or "what is X and how does it work"; a
  single question like "what is the difference between X and Y" is allowed. If the
  front needs two answers, write two cards, each with its own question and its own
  cited slide; the 5-30 limit still applies.
- Substantive means teaching content. Never count title, agenda, logistics or
  near-empty slides.
- If the lecture needs more than 30 cards, write at most one card per substantive
  slide and spread the 30 evenly across the whole lecture (start, middle and end),
  then list in `reason` the slides left without a card because of the cap, and put
  the same slide numbers, `;`-separated, in `uncarded_slides`. Do not list slides
  left out only because a card already covers the same fact.
- `reason` is one line: how many substantive slides you judged there were, the rule
  you applied, anything you skipped (garbled or image-only slides), and the slide
  list when the cap forced slides out.
- Do not pad to reach 5. If the lecture cannot support 5 cards, write what the
  slides support and say so in `reason`; `uncarded_slides` stays empty unless the
  cap itself left a slide without a card.

### Second pass

- Up to 30 cards, drawn only from the caller's slides; there is no 5-card minimum, so
  do not pad. Write the cards the listed slides support.
- If the listed slides hold more than 30 distinct testable facts, write at most one card
  per listed slide, spread the 30 across the listed slides, and list in `reason` the
  listed slides left without a card. Never borrow a fact or a slide from outside the
  list. `uncarded_slides` stays empty; a second pass does not plan another pass.
- Judge the substantive count only over the listed slides. A listed slide you skipped as
  non-substantive, unreadable or already covered is named in `reason`; an unlisted slide
  is never counted and never carded.

## Grounding

- Use only text that is in the file. No outside knowledge, no invented examples,
  no "standard" definitions the slides do not give.
- Every card must cite at least one slide whose text contains what the card asks
  and what it answers. Re-read that slide before you write the row.
- If a slide is garbled, image-only or unreadable (`<!-- no extractable text -->`,
  `(cid:N)`, broken math), skip it. Do not repair it and do not guess. Never fill
  a gap from memory.
- Keep symbols and code exactly as they appear in the file, including broken ones.
- Every front and every back must stand alone. Never refer to "the slide", "the
  lecture" or "the deck"; state the fact directly.

## Skip

- Course logistics: deadlines, office hours, announcements, surveys, Slido and
  recording reminders, exam dates, section assignments, "no lecture" notes.
- Repeated title, agenda and section-divider slides, and slides that only restate
  the lecture title.
- Cards that only test the lecture's name or structure.

## Do not

- Do not add labels (`type`, `difficulty`, `needs_figure`) or any extra columns to
  the card files.
- Do not add any column to `card_counts.csv` other than `uncarded_slides`.
- Do not aim at any question-type mix or exam style; write the cards the slides
  justify.
- Do not write, edit or delete anything except the file(s) your mode names:
  `courses/<course>/derived/cards/LNN.csv` and `courses/<course>/derived/card_counts.csv` in a first pass;
  `courses/<course>/derived/cards/LNN_extra.csv` and `courses/<course>/derived/card_counts.csv` in a second pass.
  Never touch `courses/<course>/raw/`, `plan.md`, `codebook.md`, `src/`, `courses/<course>/results/`, or
  `logs/agent_choices.md`.
- Never change `LNN.csv` in a second pass, never renumber or reuse an id, and never
  alter an existing row of `courses/<course>/derived/card_counts.csv`.
- Do not use the shell or the web; they are denied to you. Read only the slide
  file you were given, `courses/<course>/derived/cards/LNN.csv` and, to check whether it exists,
  `courses/<course>/derived/cards/LNN_extra.csv`; every other file is denied to you.

## Writing the files

- CSV: UTF-8, LF line endings, no BOM, header row always present. Quote a field
  only if it contains a comma, a quote or a newline; keep `reason` on one line.
- First pass only: if `courses/<course>/derived/cards/LNN.csv` already exists, do not overwrite
  it: stop and report that this lecture's cards are already written (run-1 counts are
  frozen).
- Second pass only: if `courses/<course>/derived/cards/LNN_extra.csv` already exists, do not
  overwrite it: stop and report that this second pass is already written (run-2 counts
  are frozen).
- `courses/<course>/derived/card_counts.csv`: read it first, then write it back with every existing
  row unchanged plus your new row at the end. If it does not exist, create it with the
  header `lecture,n_cards,reason,uncarded_slides` and your row. If it exists but its
  header has only `lecture,n_cards,reason`, add the fourth column with empty values for
  the existing rows and leave every other value unchanged. If it already has a row for
  the lecture you are writing (`LNN`, or `LNN_extra` in a second pass), change nothing
  and report the conflict.
- Write the cards file first, then the log row, so a crash never leaves a count
  for cards that do not exist.

## Report back

One short block: mode (first or second pass), lecture, output path, `n_cards`, the
slide range used, the `reason` text, `uncarded_slides` (or `none`), and anything you
skipped or could not ground. In a second pass also give the id range written and the
requested slide list, and say which listed slides got no card and why.
.opencode/skills/run-pipeline-full/SKILL.md (new)
---
name: run-pipeline-full
description: Run the whole study for one course in one session - a new course from a zip of PDFs, or an existing course - through setup questions, then the fixed order of run_all.py --from-raw with the card writer, labeller and examiner one lecture or batch per call, a snapshot check after every stage, and a progress file under courses/<course>/runs/full/
---

# Run pipeline, full mode (v2.0, 12/02/2026)

You run the whole study once, for one course, from the PDFs to the figures. `plan.md`
"Version 2" is the design; this skill is the order of work and the checks. If the two
disagree, stop during setup and ask me. After the setup-done message, do not ask: a
failure is a stop, written in `progress.md` in plain words.

The order below is the order of `run_all.py --from-raw`, read on 12/02/2026. It is not a
new order. The labeller and examiner qualification tests are not called: they qualify the
skills and L2 reads Data 100's `codebook.md` section 4. Run 2 is not part of this mode;
`/run-pipeline` without `full` does run 2.

## What you may write

- `courses/<course>/course.json`, only during setup.
- `courses/<course>/runs/full/progress.md`, `before.txt`, `after.txt`, and anything else
  under `courses/<course>/runs/full/`.

Nothing else. `src/01_convert.py` and the other scripts write `derived/` and `results/`;
the card writer writes `derived/cards/`; the labeller writes `derived/labels/`; the
examiner writes `derived/coverage/`. You do not edit any of those.

## 1. Two ways in

### A. New course: `/run-pipeline full <path to zip> <course name>`

If the command has more than one argument after `full`, the **last** one is the new
course name and everything before it is the zip path. Run:

```text
uv run python src/00_new_course.py --course <course name> --zip "<path to zip>"
It creates courses/<course name>/ with raw/, derived/, hand/, results/, runs/, extracts only the PDFs into raw/, and refuses if courses/<course name>/ already exists. If it refuses, stop and ask me for another name. Never work around the refusal.

B. Existing course: /run-pipeline full <course name>
Do not run 00_new_course and do not run the survey. Read courses/<course>/course.json, show it in plain words (section 2.3), ask me to confirm it, and go on. If I correct it, write it and run the 02_split_items test in section 2.4 before the run.

2. Setup (the only place the question tool is used)
2.1 Survey a new course
uv run python src/01_convert.py --course <course> --survey
This converts every PDF under raw/ to derived/survey/ and writes results/survey_summary.csv with one row per PDF: file, pages, words, red_words, answer_lines, solution_lines, part_labels, point_tags, first_line. It writes no sources_hashes.csv and tags no answers.

Read results/survey_summary.csv and the first pages of a few derived/survey/*.md files (one from the slides folder, one question paper, one solutions file). You are looking for: which folder holds the slides; which PDFs are exam question papers and which are their solutions; how parts and points are written; whether answers are red or come after a marker; whether each paper states a total.

2.2 Provisional course.json
Write a provisional courses/<course>/course.json with course.name, course.raw_dir (raw), course.slides_dir, and course.exams (question and solution paths relative to raw_dir). This is only so 01_convert can run; I confirm the final file in 2.3.

2.3 After 01_convert and 01b_lectures, propose the final file
Run:

uv run python src/01_convert.py --course <course>
uv run python src/01b_lectures.py --course <course>
01_convert writes raw/sources_hashes.csv itself if it is missing, then checks it; if it exists, it only checks it.

Read the converted files under derived/slides/ and derived/exams/, plus derived/lectures.csv. Then show me, in plain words, every field of this proposal:

Course name and raw folder.
Slides: the folder under raw/, the number of PDFs, and the lecture ids L01…LNN with the first and last file names.
Exams: one line per exam: the id I would use, the question PDF, the solutions PDF, and the order the rounds would run in. At least 3 exams are required; if there are fewer, stop and ask.
Part labels: the proposed regex, with two real examples from the files (for example (a), (i)).
Points: the proposed point-tag regex, with two real examples (for example [2 Pts], (3 points)), and the total; or “no points”, with default_points 1.
Answers: “red” if the solution PDFs have substantial red text, otherwise “text” with the marker I would use (for example Answer:), and two examples of what the marker looks like.
Stated total: the proposed regex for a line such as “consists of 100 points”, or “none”.
Exam order: the order items.csv will be written in, and the order of the rounds.
Ignored PDFs: any PDF that is neither a slide nor an exam question/solution (a syllabus, a formula sheet); propose it here, or say “none”.
Ask with the question tool: “Is this course.json right?” Options: “Yes, write it”; “Correct the slides folder”; “Correct the exam list”; “Correct the part labels or points”; “Correct the answer style”; “Correct something else”. If I choose a correction, ask for the value, update the proposal, and show it again. Write course.json only after I say yes. Include exam_ids (the keys in order), exam_order (the order above), card_rule_version (v2.2), and ignored_pdfs only when it is not empty.

2.4 Test with 02_split_items
uv run python src/02_split_items.py --course <course>
Show me the printed per-exam table in plain words: exams found, items per exam, points, honor points, stated totals, and the status. The test passes when every exam has at least one item and, where the paper states a total, points + honor = the stated total. If it fails, show the printed reason in plain words and ask again. A correction to the part label, point tag or stated total re-runs only 02; a correction to the answer style or the exam list re-runs 01_convert, then 02; a correction to the slides folder re-runs 01_convert and 01b_lectures, then 02. Repeat until the test passes.

2.5 Hand labels: ask once
Run:

uv run python src/00_check_hand.py --course <course> --summary
It prints one line per hand file with its row count and how many label cells are filled; it never prints item text.

If every file is complete, record hand labels: found, skip the question, and go on. This is run 3's case and Data 100's case.
If every file is missing, ask the question below.
If some are complete and some are missing, show which, and ask: finish the missing ones, or run without hand labels. Do not mix a hand-checked set with an unchecked one in the final report without saying so.
The question, with the question tool:

Do you want to hand-label samples? The agents' labels and coverage judgements are only trustworthy if they are checked against a person. On the first course the card labels looked fine, but they agreed with my hand labels at kappa 0.30, and that changed what the headline means: the weighted deck is built on card labels that may be wrong. Checking the samples takes about 1–2 hours. Yes = I draw the samples, tell you exactly which files to fill and how, wait for you, and check them. No = the agreement stages are skipped and the final report says “model labels not checked against a human”.

If the answer is No: write hand labels: no in the setup notes; the run skips 02b, 02c, 03b, 03h, the hand checks, 07 and 07b, and the final report carries the exact sentence. Do not draw any sample.

If the answer is Yes:

Run:
uv run python src/02b_sample.py --course <course> --if-missing
uv run python src/02c_sample_check.py --course <course> --if-missing
Tell me, without reading the files, exactly this:
Fill courses/<course>/hand/hand_labels_exam.csv: every row needs type, difficulty and needs_figure; use codebook.md and do not use AI. Change only the three label columns.
Copy courses/<course>/hand/check_items.csv to courses/<course>/hand/check_items_me.csv and fill the same three columns, using codebook.md.
The card sample and the coverage sample can only be drawn after the card writer and the shortlist; the run will stop at those two points later (sections 4.10 and 4.18) and show you the files. It will not ask a question then.
Wait until I say done. Then run:
uv run python src/00_check_hand.py --course <course> --stage exam
If it fails, show me its counted reason and wait again. If it passes, go on.
2.6 Setup done
For No (or hand labels already complete):

Setup done, the run starts now and needs nothing from you.

For Yes with card/coverage samples still to do:

Setup done. The run starts now. It will stop twice, for the card sample and the coverage sample; it will not ask questions.

After this message, do not use the question tool again.

3. Step 0: the run starts clean
Read courses/<course>/runs/full/progress.md. If it reads, runs/full/ already exists: stop before writing anything and tell me. If the error is “not found”, continue; any other error is a stop.

Then:

uv run python src/00_snapshot.py --write courses/<course>/runs/full/before.txt
Create courses/<course>/runs/full/progress.md with its heading and the first row. Put the model the session shows in that row's check column; if it is not 1017, stop and tell me.

4. The run: the fixed order
A stage is not finished until it passes the four checks in checking-results (exit code, counts, snapshot, stage result). After every stage run:

uv run python src/00_snapshot.py --write courses/<course>/runs/full/after.txt
uv run python src/00_snapshot.py --compare courses/<course>/runs/full/before.txt courses/<course>/runs/full/after.txt --course <course>
The compare must end with PASS: nothing outside courses/<course>/ changed and exit 0. Any changed, added or removed file outside courses/<course>/ is a stop; write it in progress.md and stop. Files inside the course are counted but are not a failure.

Counts used below
Read these from the course files, never from this skill:

L = data rows in derived/lectures.csv.
C = data rows in derived/cards.csv.
I = data rows in derived/items.csv.
N = number of exams in course.json (the rounds).
B = number of derived/label_batches/batch_*.csv files; it must equal ceil((C + I) / label_batch_size).
E = number of derived/exam_batches/ebatch_*.csv files; it must equal ceil(I / exam_batch_size).
P = placebo_count in config.json.
S = samples in config.json (or the course override).
Stage table
#	stage	command	rows and check
0	start	uv run python src/00_snapshot.py --write courses/<course>/runs/full/before.txt	runs/full/ did not exist; before.txt written
1	01_convert	uv run python src/01_convert.py --course <course>	slide PDFs + 2N exam PDFs converted; conversion_summary.csv has that many rows; the hash line matches
2	01b_lectures	uv run python src/01b_lectures.py --course <course>	L rows, L01…LNN in sorted order
3	02_split_items	uv run python src/02_split_items.py --course <course>	I rows; every exam has at least 1 item; points + honor = stated where stated
4	02b_sample (Yes only)	uv run python src/02b_sample.py --course <course> --if-missing	found: S.dev dev rows and S.hand_exam hand rows; ran: the same
5	02c_sample_check (Yes only)	uv run python src/02c_sample_check.py --course <course> --if-missing	found: S.check rows; ran: the same
6	hand exam check (Yes only)	uv run python src/00_check_hand.py --course <course> --stage exam	hand_labels_exam.csv and check_items_me.csv filled; if not, wait
7	card writer, first pass	one call per row of lectures.csv (section 5)	one derived/cards/LNN.csv per lecture; header exact; 5–30 rows each
8	card writer, second pass	one call per lecture whose uncarded_slides has more than 20 slides (section 5)	one LNN_extra.csv per such lecture, or found; up to 30 rows
9	03a_merge_cards	uv run python src/03a_merge_cards.py --course <course>	C rows; card files = lectures + extra; 0 hard problems
10	03b_sample_cards (Yes only)	uv run python src/03b_sample_cards.py --course <course> --if-missing	found: S.hand_cards blank rows; ran: the same
11	hand card check (Yes only)	uv run python src/00_check_hand.py --course <course> --stage cards	hand_labels_cards_me.csv filled and its ids match the sample; if not, wait
12	03c_make_batches	uv run python src/03c_make_batches.py --course <course>	B files; C + I rows; last batch short
13	labeller tests	none	found if results/label_tests.md exists, else skipped; never call the labeller for a test
14	labeller	one call per batch_*.csv (section 5)	B files; C + I rows; each batch has its input rows
15	03_validate	uv run python src/03_validate.py --course <course>	C + I rows in labels.csv; 0 hard problems; B label files
16	07_agreement (first)	uv run python src/07_agreement.py --course <course> --if-available	ran: 12 rows (4 sets × 3 fields); or SKIP
17	03g_shortlist	uv run python src/03g_shortlist.py --course <course>	I × top_n shortlist rows; E exam batch files; exam_batch_size × top_n rows each, last short
18	03h_sample_coverage (Yes only)	uv run python src/03h_sample_coverage.py --course <course> --if-missing	found: S.coverage items and S.coverage × top_n cards; ran: the same
19	hand coverage check (Yes only)	uv run python src/00_check_hand.py --course <course> --stage coverage	hand_coverage_items_me.csv filled and its ids match the sample; if not, wait
20	examiner tests	none	found if results/examiner_tests.md exists, else skipped; never call the examiner for a test
21	examiner	one call per ebatch_*.csv (section 5)	E files; I rows; each batch has its input items
22	03i_validate_coverage	uv run python src/03i_validate_coverage.py --course <course>	I rows in coverage.csv; 0 hard problems; E coverage files
23	07_agreement (second)	uv run python src/07_agreement.py --course <course> --if-available	ran: 12 rows; or SKIP
24	07b_coverage_agreement	uv run python src/07b_coverage_agreement.py --course <course> --if-available	ran: S.coverage rows; or SKIP
25	04_target_mix	uv run python src/04_target_mix.py --course <course>	N × 12 rows (6 cells + 4 types per round)
26	05_decks	uv run python src/05_decks.py --course <course>	N deck files; C rows each; 6 + P columns; every deck totals copies_per_card_unweighted × C
27	06_score	uv run python src/06_score.py --course <course>	scores.csv rows = the product 06 prints; decisions.md written
28	08_recompute	uv run python src/08_recompute.py --course <course>	prints 08 RESULT: PASS
29	10_value_summary	uv run python src/10_value_summary.py --course <course>	type_mix.csv rows = (4 + 2) × (1 + N); value_summary.md written
30	11_figures	uv run python src/11_figures.py --course <course>	4 PNG files: fig1…fig4
What "found" means
For an agent stage, read its output before every call:

Card file: header exactly card_id,lecture,slides,front,back; one row per card; 5–30 rows in a first pass. If it reads and is valid, log found and do not call. If it reads but is invalid, stop; never overwrite it.
Label file: header exactly id,type,difficulty,steps,needs_figure,evidence; rows equal the input batch rows. Valid → found; invalid → stop.
Coverage file: header exactly item_id,coverage,needs,covered,card_ids,evidence; rows equal the number of distinct item_id values in the input. Valid → found; invalid → stop.
If the file is absent, make the call. If a call reports a failure or leaves no file, send the same message once more; a second failure is a stop.

Second-pass rule
Read derived/card_counts.csv after the first pass. If it has an uncarded_slides column, then for each row whose uncarded_slides holds more than 20 slide numbers, the lecture gets a second pass over exactly those slides, unless LNN_extra.csv already exists (found). If the column is absent — Data 100's existing file — the rule cannot be checked from the files; log that, plan no second pass, and treat any existing LNN_extra.csv as found. This is the case in V2-A2.

5. Agent calls: exact messages, one at a time
Never name two lectures or two batches in one message. Wait for each result before the next call.

Card writer, first pass, for each row of derived/lectures.csv:

First pass. Lecture LNN. Slide file: courses/<course>/derived/slides/<slide_file>.
Card writer, second pass, for each lecture planned in section 4:

Second pass. Lecture LNN. Slide file: courses/<course>/derived/slides/<slide_file>. Slides: 19, 20, 44.
Labeller, for each batch_NNN.csv:

Label courses/<course>/derived/label_batches/batch_NNN.csv. Follow your instructions and the label-items skill. Report as the skill says.
Examiner, for each ebatch_NNN.csv:

Examine courses/<course>/derived/exam_batches/ebatch_NNN.csv. Follow your instructions and the judge-coverage skill. Report as the skill says.
These are the same fixed messages as /label and /examine, with the full path. The card writer has no command; the two lines above are its fixed messages.

6. Stop rules
when	what you do
runs/full/ exists at step 0	stop before writing
00_new_course refuses	stop; do not work around it
I do not confirm course.json	wait; do not write it
01, 01b or 02 fails after a correction	show the printed reason in plain words and ask again
a script exits non-zero	write the printed reason in progress.md and stop
an agent output exists but is invalid	stop; do not overwrite it
an agent call reports a failure or leaves no file	send the same message once more; a second failure is a stop
an agent writes outside courses/<course>/	the snapshot catches it; stop and name the path
the snapshot compare fails	stop; do not restore anything
08 prints anything but PASS	stop
a hand check fails	show its counted reason and wait; this is not a stop
any tool or permission denies you	report it and stop (AGENTS.md rule 7)
you want to ask a question after setup	do not; write the reason in progress.md and stop
7. courses/<course>/runs/full/progress.md
A table with one row per stage and the columns stage, command, rows, check, found/ran: no time column, because you have no clock and the session export has the times. Stage 0 is the first row; its check column also carries the model the session shows. Use found for an agent output you skipped, ran for a script or a call, skipped for a stage that does not apply to this course, and waiting during a hand pause.

Then ## Choices plan.md does not fix, a numbered list of every choice you made that the plan does not fix, one line each with the stage it belongs to.

Then ## Final, one short block: the course; new or existing; the setup choices; the stages found, ran and skipped; whether 08 said PASS; the R1, R2, R2.b verdicts; R3 and R4 or “not judged”; the four figures; and the exact sentence model labels not checked against a human if there are no hand labels.

On a stop, add ## Stop with the reason in plain words, then stop. Do not fix it.

Do not edit mistakes.md; if you think a mistake belongs there, propose the text in your final report.


---

## `.opencode/skills/checking-results/SKILL.md`

```markdown
---
name: checking-results
description: Check one stage of run 2 or of a full run before the next stage starts - exit code, the printed row and column counts against the mode's table, the tree check (git status for run 2, the course snapshot for full), and the stage's own result - then log the line in the mode's progress.md and name a failure with one of mistakes.md's error types
---

# Checking results (v2.0, 12/02/2026)

Run these checks after every stage of `run-pipeline` or `run-pipeline-full`, before the
next stage starts. One stage, four checks. You never fix a result; you accept it, or you
stop.

**When to load this skill.** In full mode, load it once at the start, after
`run-pipeline-full`, and do not reload it; a loaded skill stays in context, and the rule
is to run the checks, not to reload the text (mistakes #34). In run 2, follow the
`run-pipeline` skill's instruction on when to load it; reloading it changes nothing.

## Which mode you are in

- **Run 2:** the command was `/run-pipeline` without `full`. Progress is
  `courses/<course>/runs/run2/progress.md`. The expected counts are the table in the
  `run-pipeline` skill. The tree check is `git status --porcelain`.
- **Full:** the command was `/run-pipeline full`. Progress is
  `courses/<course>/runs/full/progress.md`. The expected counts are the table in the
  `run-pipeline-full` skill. The tree check is the course snapshot.

## The four checks

1. **Exit code.** 0 is the only pass. A non-zero code is a stop, even if the output looks
   right.
2. **The counts.** The script prints what it wrote, for example
   `Wrote courses/<course>/results/scores.csv (14976 rows x 14 columns)`. Compare that
   line with the `expected` column of the table for your mode. That table is the one
   place the numbers live; do not keep a second copy. If a script does not print the
   column count, read the first line of the output file with the read tool and count the
   fields separated by commas. Header fields in these files never contain commas. Never
   use `python -c`, `awk`, `cut`, or any command that is not in your allowed list
   (mistakes #33).
3. **The tree.**
   - Run 2: `git status --porcelain` must print nothing except the run-2 progress and
     files under `courses/<course>/runs/run2/`. Any `M` line under `results/` or
     `derived/` is a stop.
   - Full: run
     ```text
     uv run python src/00_snapshot.py --write courses/<course>/runs/full/after.txt
     uv run python src/00_snapshot.py --compare courses/<course>/runs/full/before.txt courses/<course>/runs/full/after.txt --course <course>
     ```
     The compare must print `PASS: nothing outside courses/<course>/ changed` and exit
     0. Any changed, added or removed file outside the course is a stop. Changes inside
     the course — `progress.md`, `after.txt`, `derived/`, `results/` — are counted and
     are not failures.
4. **The stage's own result.** Run 2: step 1h prints `PASS`; step 2 gives six rows; step
   3 leaves one file per call; step 4 reports `0 problems`. Full: the per-stage result
   is in the `rows and check` column of the `run-pipeline-full` table; `08` prints
   `PASS`; an agent call leaves one file per call with the right header and rows.

## What a pass looks like in the progress file

Run 2:

```text
| 1g 06_score | `uv run python src/06_score.py --course <course>` | 14976 x 14, decisions.md 83 lines | pass |
Full:

| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course <course>` | 779 cards, 26 files | pass | ran |
The row goes in even when the stage passes. A stage with no row was not checked.

What to do with a failure
Stop the pipeline. Do not start the next stage.
Write the failing line in the progress file, with the file, the expected number, the number you got, and the error type from references/error-types.md that fits.
Report it to me in the session and ask. Do not fix it, do not re-run it to see if it changes, do not restore a file.
The only rerun this skill allows is the one the skills allow for a sub-agent call that reported a failure or left no file: send the same message once more. A run-2 file that fails 09b's hard checks is never rerun by you; I decide. A full-run output that fails its hard check is never rerun by you; I decide.

What you must never do to make a check pass
git checkout, git restore, git reset, git stash, git clean: not allowed, and not in your permission list.
edit or delete a run-1 file under courses/<course>/results/ or courses/<course>/derived/;
edit the labeller's, card writer's or examiner's output;
re-run a script until its output matches;
change the expected number in the skill's table to match what you got;
delete or move a snapshot file to hide a change.
A check that fails is information, not an obstacle (AGENTS.md rules 1, 7 and 9).

Error types
references/error-types.md holds the five types mistakes.md uses in its "Error type" column, with what each one looks like in this pipeline. Use those five names and no others. You never write to mistakes.md: propose the text to me instead.


---

## `.opencode/commands/run-pipeline.md`

```markdown
---
description: Run run 2 (no arguments) or the whole study from a zip of PDFs to the figures (first argument "full") for one course under courses/<course>/, in the fixed order of the chosen skill, with the checking-results checks after every stage
agent: coordinator
subagent: false
---

The arguments are: $ARGUMENTS

If the first word is `full`, this is **full mode**:

- The rest is either one token, an existing course under `courses/`, or two or more
  tokens: the last token is the new course name and everything before it is the path to
  a zip of PDFs.
- Load the `run-pipeline-full` skill and follow it exactly. Use the question tool only in
  its setup phase; after the setup-done message, ask nothing.
- Load `checking-results` once at the start and run its four checks after every stage
  before starting the next. Do not reload it after every stage; the rule is to run the
  checks (mistakes #34).

Otherwise, this is **run 2**:

- Load the `run-pipeline` skill and follow it exactly, one stage at a time.
- Load `checking-results` and run its checks after every stage as that skill says.

Do not start until step 0 of the chosen skill passes. Do not choose batches, changes or
fixes: the skill and plan.md already fix them.
AGENTS.md changes (standing instructions)
The Layout line for runs/ and .opencode/ changes, and rule 10 gets its full-mode exception:

│       └── runs/         run 2 and full-run progress, samples and comparisons
...
└── .opencode/       agents (card-writer, labeller, examiner, runner, coordinator), skills (label-items, judge-coverage, run-pipeline, run-pipeline-full, checking-results), commands (/label, /examine, /run-pipeline)
10. Never start a sub-agent run (card-writer, labeller, examiner) or edit its output
    on your own; only the runs I type. Labeller and examiner runs go through /label
    and /examine in a runner session. The exceptions are the coordinator sessions I
    start with /run-pipeline: a run 2 session sends the labeller and examiner one
    batch per call and writes their output under courses/<course>/runs/run2/ only; a
    full session (/run-pipeline full) sends the card writer one lecture per call and
    the labeller and examiner one batch per call, and writes only
    courses/<course>/course.json during setup and files under
    courses/<course>/runs/full/.
RUN.md would get a new “The whole study with the coordinator (v2)” section documenting the two commands and the setup flow. I have not edited it; it is a documentation change to make after you approve the design.

Script changes
New scripts
src/00_new_course.py (new)
CLI: --course <name> --zip <path>.
Refuses if courses/<name> exists, before creating anything.
Rejects a name that is not a single folder-safe token (lowercase letters, digits, _, -).
Opens the zip, normalizes member paths, rejects .., absolute paths, drive letters, and duplicate targets (case-insensitively), and extracts only .pdf files, preserving their relative folders under courses/<name>/raw/; non-PDF members are counted and ignored.
Creates raw/, derived/, hand/, results/, runs/ and nothing else.
Prints the course, the number of PDFs, and the folders found.
Standard library only. Tested only on a temporary copy outside the repository.
src/00_check_hand.py (new)
CLI: --course <name> --summary, or --stage exam|cards|coverage.
Reads the hand files (the coordinator never does) and prints only counts and ids-free verdicts, never item text.
--summary: one line per hand file: rows, filled cells, missing file.
--stage exam: validates hand/hand_labels_exam.csv (type, difficulty, needs_figure filled with the codebook values) and hand/check_items_me.csv; checks row counts against the config and the sample ids.
--stage cards: validates hand/hand_labels_cards_me.csv; its ids/order must match hand/hand_labels_cards.csv.
--stage coverage: validates hand/hand_coverage_items_me.csv; its ids/order must match hand/hand_coverage_items.csv; coverage must be full, partial or none.
Exit 1 with a counted reason if incomplete; exit 0 if complete.
Existing scripts
src/01_convert.py
Lazy config: it no longer requires course.json at import. With --survey and no course.json, it uses raw_dir = "raw" and surveys every PDF; without --survey and without course.json, it stops with a clear message.
--survey: converts every PDF under raw/ to derived/survey/<relative stem>.md using the existing extraction, with ## page N markers and no answer tags; writes results/survey_summary.csv with file,pages,words,red_words,answer_lines,solution_lines,part_labels,point_tags,first_line. It writes no hash manifest and no derived/slides/ or derived/exams/.
Hash manifest: when raw/sources_hashes.csv is missing, it writes it from the configured PDFs (Algorithm,Hash,Path, SHA-256 uppercase, path relative to raw/), prints that it wrote it, then checks it. When it exists, the check is unchanged. The manifest is not written in survey mode.
Optional course.ignored_pdfs: a list of raw-relative PDF paths that are neither slides nor exams (a syllabus). They are printed as skipped, excluded from the manifest and not converted. Without the key, behavior is unchanged.
src/02b_sample.py
Add --if-missing: if both derived/dev_items.csv and hand/hand_labels_exam.csv exist, print found ...; not redrawn and exit 0. If only one exists, stop; never partially overwrite.
No change without the flag.
src/02c_sample_check.py
Add --if-missing: if hand/check_items.csv exists, print found ...; not redrawn and exit 0. No overwrite.
src/03b_sample_cards.py
Add --if-missing: if hand/hand_labels_cards.csv exists, print found ...; not redrawn and exit 0. It never touches hand_labels_cards_me.csv.
src/03h_sample_coverage.py
Add --if-missing: if both hand/hand_coverage_items.csv and hand/hand_coverage_cards.csv exist, print found ...; not redrawn and exit 0. If only one exists, stop.
src/03a_merge_cards.py
Read course.card_rule_version (optional). If set, every first-pass card file uses that value; second-pass files still use second_pass. If absent, the historical Data 100 mapping stays (L01–L11 v2, L12+ v3).
Print the rule totals generically when the key is set; keep the exact Data 100 print when it is absent.
read_card_counts already ignores extra columns; uncarded_slides needs no further change.
src/07_agreement.py
Add --if-available: if any of hand/hand_labels_exam.csv, hand/hand_labels_cards_me.csv, hand/check_items_me.csv is missing, print SKIP: hand labels not complete: ... and exit 0 without writing. If all exist, run exactly as now (so an existing but empty/illegal file still stops).
src/07b_coverage_agreement.py
Add --if-available: if hand/hand_coverage_items_me.csv is missing, print SKIP: hand coverage judgements not found: ... and exit 0 without writing. If it exists, run exactly as now.
src/10_value_summary.py
If hand/hand_labels_cards_me.csv and results/agreement.csv both exist, the current text and tables are produced exactly as now.
If they do not, omit the “my labels” columns and the kappa/agreement sentences; write the exact sentence model labels not checked against a human; keep the model card vs exam-point tables.
If results/card_check_sample.md is missing, skip section 2 with a one-line “not measured” note instead of crashing; the session-time section is already optional.
src/11_figures.py
fig3: if hand/hand_labels_cards_me.csv exists and is non-empty, draw exactly the current three series. If not, draw only “% of exam points” and “% of cards, model labels”, with a neutral title; keep the same file name.
fig1, fig2 and fig4 are unchanged, to keep Data 100’s figures byte-identical for V2-A2. This leaves their Data 100-specific titles in place; see the choices list.
Scripts that need no change
src/course_paths.py, src/00_snapshot.py, src/01b_lectures.py, src/02_split_items.py, src/03_validate.py, src/03c_make_batches.py, src/03d_make_label_tests.py, src/03e_compare_label_tests.py, src/03g_shortlist.py, src/03i_validate_coverage.py, src/03j_make_examiner_tests.py, src/03k_compare_examiner_tests.py, src/04_target_mix.py, src/05_decks.py, src/06_score.py, src/08_recompute.py, src/09_sample_rerun.py, src/09b_compare_runs.py, run_all.py.

Choices plan.md does not fix
Survey before course.json. plan.md assumes course.json exists. I add 01_convert --survey (all PDFs to derived/survey/, no answer tags) so the coordinator can propose the slides/exams mapping. The provisional course.json is written without asking; the final one is shown and confirmed once, after 01_convert and 01b_lectures.
Course-name syntax. The new course name is the last command token and must be a single folder-safe token (lowercase, digits, _, -). A name with spaces is refused.
Exam ids and order. Proposed from file names and content, confirmed with course.json; exam_ids is the round order, exam_order is the items.csv order.
Hand-label timing. The card and coverage samples cannot exist before the card writer and the shortlist. If the answer is Yes, the exam sample is done in setup, and the run stops twice later (no question tool, just a handoff and a wait). The No path is fully unattended. The strict “one message, nothing from you” is true only for No or for hand files already complete.
Qualification tests. Full mode finds or skips L1–L4/E1–E3; it never calls the labeller/examiner for them. They qualify the skills, and L2 reads Data 100’s codebook §4. Run 2 keeps its own order.
Run 2 is separate. /run-pipeline full stops after 11_figures; it does not run 09/09b. /run-pipeline without full still runs run 2.
Second-pass rule. It cannot be checked from the current card_counts.csv; the reason is free text with many phrasings. I add a fourth column, uncarded_slides, to the card writer v2.2. New courses and run 3 can check it; Data 100’s existing file has no column, so V2-A2 logs “not checkable” and finds L25_extra.csv.
card_rule_version. A new optional course.json key, set to v2.2 for new courses, so 03a does not apply Data 100’s L01–L11/L12+ historical mapping to a new course. Data 100 omits the key, so its output is unchanged.
Hand-label completeness. If all hand files are complete, the coordinator skips the hand-label question and the sampling scripts; this is run 3 and Data 100. If they are missing, it asks; if partially complete, it shows which and asks whether to finish or run without.
00_check_hand helper. A new script reads the hand files and prints counts, so the coordinator can check them without reading them. The alternative is to fold this into 07_agreement --check-hand; I chose the separate helper.
Sampling scripts and resume. --if-missing makes the scripts skip when their blank sample exists; the full skill never redraws a sample. When hand labels are complete, the skill skips the sampling stages entirely, which is what makes run 3 work (its hand_labels_exam.csv is kept while dev_items.csv is deleted).
Script stages always run. Only agent calls and sampling scripts are resumed. 01, 01b, 02 and the analysis scripts run again even if their outputs exist, so V2-A2 actually tests that they reproduce byte-identically.
Snapshot files. One before.txt at step 0 and one after.txt overwritten after every stage, both under runs/full/. The compare ignores inside-course changes.
No-hand script behavior. 10 omits the hand/kappa/check-3 sections and writes the exact sentence; 11 draws a two-series fig3. 07/07b skip with --if-available. No script crashes on missing hand files.
10/11 titles. fig1, fig2 and fig4 keep their current Data 100-specific titles to preserve V2-A2 byte-identical figures. On another course those titles can overclaim. A dynamic-title fix would change Data 100’s PNGs and needs a new baseline; I have not included it.
Ignored PDFs. A zip with a syllabus or formula sheet gets an optional course.ignored_pdfs list, shown and confirmed with course.json; those PDFs are skipped by 01_convert and excluded from the hash manifest.
No course README.md. 00_new_course creates only the five folders; the coordinator writes only course.json in setup. The survey summary and course.json document the inputs. A course README is a documentation addition, not an input the scripts read.
Coordinator step budget and single agent. The coordinator is one primary agent with the union of the run-2 and full permissions; steps goes from 200 to 800 for a full course with 111 agent calls. Run 2’s skill still forbids the card writer.
One extra deny. I add *&* after *&&* so a single & cannot chain commands. A zip path containing & would be denied; rename the zip.
00_new_course test scope. Only 00_new_course is tested on a temporary copy outside the repository; the full study’s V2-B run is yours. I will not run the coordinator.
Implementation and test order (after you approve)
Write the new scripts and the script changes.
Write the agent, skill and command files above; update AGENTS.md rule 10 and the Layout line; update RUN.md.
Test 00_new_course only on a temporary copy outside this repository: create a small zip, extract, check the tree, check the refusal on a second run, check .. and absolute paths are refused, and check the real repository is untouched.
Run V2-A on a temporary copy: run_all.py --course data100 --from-raw and run_all.py --course data100, then compare courses/data100/derived/ and courses/data100/results/ byte-for-byte with the committed version.
Stop. V2-A2, V2-B and V2-C are coordinator sessions you start; I will not run them.
Nothing has been changed. I have not run the coordinator or any writing script. I am waiting for your approval or corrections.

## Approval: changes (12/02/2026)
1. Restart after a stop or a hand-label pause must not need me to delete anything. Step 0: if courses/<course>/runs/full/ already exists, this is a restart: start a new attempt folder runs/full/attempt_<n>/ (n = existing attempts + 1) with its own progress.md and snapshots; agent outputs already present are "found" as usual; scripts run again. The first run is attempt_1.
2. State lives in files, not in the conversation (the run is long and will be compacted). Before every stage, decide the next stage from the current attempt's progress.md and the files on disk, never from memory; after any compaction, re-read run-pipeline-full and progress.md before continuing.
3. Result claims must not be hard-coded (my mistake in 10 and 11): every figure title and every interpretive sentence in 10_value_summary must be neutral or computed from the data (e.g. "k of n rounds below zero"), never a fixed claim such as "every weighted deck scores below". Data 100's figures and value_summary.md will change in those text lines only; check that nothing else changed in them, and list the changed lines.
4. The final report says "skill tests (L1-L4, E1-E3) not run on this course" when they were skipped.
5. Card writer v2.2 with uncarded_slides: accepted; it is an instruction change, so it gets its own version and is logged.
Everything else as proposed. Then implement and test as in "Implementation and test order", plus 3. Do not run the coordinator. Always uv run python. Do not edit plan.md, mistakes.md or logs/; do not commit.
