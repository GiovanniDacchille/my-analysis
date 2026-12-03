# How to run this project

Everything runs from the repository root. You need:

* Python 3.13 and uv. Run `uv sync` once (it installs pandas, matplotlib and pdfplumber from `pyproject.toml`). Always run scripts with `uv run python …`: the system Python, with another pdfplumber version, changes the converted text (plan.md, "Running it").
* The OpenCode desktop app, opened in this folder, for the agent stages. The agents in `.opencode/agents/` name their models; the coordinator runs on DeepSeek V4.1 Flash 1017 with the Label variant (temperature 0), which you choose in the session's model menu.

Each course is one folder under `courses/`. With more than one course folder (as now), every script needs `--course <name>`.

## 1\. Quick check, no AI (about 3 seconds)

```
uv run python run\_all.py --course data100
```

Reruns everything after the agents and my hand labels on Data 100: validation (03, 03i), agreement with my hand labels (07, 07b), the analysis (04, 05, 06), the independent recompute (08), the value summary (10) and the figures (11). It stops at the first failure, and 08 must print `PASS`. On the committed data every output comes out the same as in git. On Mac or Linux, `git status` shows `courses/data100/results/decisions.md` as changed: 06 writes Windows line endings on Windows; the text is identical (`git diff --ignore-cr-at-eol` shows nothing).

## 2\. The whole study on a course, in one command

In OpenCode: a new session, agent **Coordinator**, model **DeepSeek V4.1 Flash 1017 → Label**. Then type one of:

```
/run-pipeline full "<path to zip>" <new course name>    # a new course from a zip
/run-pipeline full <course name>                        # a course already in courses/
```

### What the zip must hold

* **PDFs with a text layer** (not scans: there is no OCR). Other files in the zip are ignored.
* **The slides in their own folder** (for example `slides/`), one PDF per lecture, named so that sorting by name gives the lecture order (`Lecture01`, `Lecture02`, not `Lecture1`, `Lecture10`). A zip with slides and exams in one flat folder stops at setup (mistakes.md #45).
* **At least 3 past exams, each a question PDF and a solutions PDF** (for example in `exams/`). File names can be anything; the coordinator pairs them and you confirm.
* In the exams: each part has a label such as `(a)`; answers in the solutions are red, or follow one fixed marker such as `Answer:` or `Solution:`.
* Optional: points per part (`\[2 Pts]`, `(3 points)`; without them each part counts 1), a stated total ("Total: 60 points"), running heads and page footers (the coordinator proposes a setting that drops them).

Keep any answer key or private file out of the zip.

### Setup: the only part where it asks you something

1. **New course:** it unpacks the PDFs into `courses/<name>/raw/`, converts them, and shows the proposed `course.json` in plain words: the slides and lecture ids, the exam pairs and their order, how parts, points and answers are written, the question-header and page-furniture settings. Check them against your PDFs. Choose **"Yes, write it"**, or a correction. It then tests the settings with `02\_split\_items`: every exam must have items, and where a paper states a total, the points must add up to it.
2. **Existing course:** it shows the course.json and asks; **"Yes, it is right (nothing is written)"** changes nothing.
3. **Hand labels:** it explains why they matter and asks once. **No** runs everything unattended; the report then says "model labels not checked against a human". **Yes** is described in section 4.

After "Setup done", it asks nothing more.

### While it runs

* The coordinator runs the scripts and calls the card writer (one lecture per call), the labeller and the examiner (one batch per call). After every stage it checks the exit code and the row counts, and that no file outside `courses/<course>/` changed.
* Keep the computer awake and OpenCode open. A small course (5 lectures, 3 exams) takes about an hour; Data 100 takes several hours.
* Everything it does is written to `courses/<course>/runs/full/attempt\_<n>/progress.md`.

### What you get

The last message ends with a block "For the student", with fixed wording. All under `courses/<course>/`:

* **Flashcards:** `derived/cards.csv` (`card\_id, lecture, slides, front, back`), and one file per lecture in `derived/cards/`. The CSV imports into a flashcard app such as Anki.
* **Type and difficulty** of every card and past exam item: `derived/labels.csv`.
* **Which cards answer which past exam question:** `derived/coverage.csv` (full, partial or none). Items marked none are what the exams asked that no card covers.
* **The answer to the study question, in words:** `results/decisions.md`; the pictures `results/fig1…fig4.png`; cards vs exam points by type: `results/value\_summary.md`.

## 3\. If the run stops

The coordinator never repairs anything. It writes the reason in the attempt's `progress.md` and in its last message, and stops. **To continue, start a new session (Coordinator, 1017 Label) and type `/run-pipeline full <course name>` (no zip).** It opens the next attempt (`attempt\_2`, `attempt\_3`, …), skips setup, keeps every file already made ("found") and goes on. Never delete or edit an attempt folder, and never edit an agent's output by hand.

|What the stop says|What to do|
|-|-|
|A hard check failed on a label or coverage file (an id that is not in the input, a card outside the item's 15)|Move only the named file into the stopped attempt's folder, for example `runs/full/attempt\_1/coverage\_invalid/`, then restart. The missing file gets one new agent call. If the same file fails again, stop there and report it: a rerun fixes a random slip, not a repeated one (mistakes.md #51).|
|`03a` found a card row with the wrong number of fields|Move all files in `derived/cards/` and `derived/card\_counts.csv` into the attempt's folder (for example `cards\_invalid/`), so every lecture is rewritten with the same rules, then restart.|
|An agent call failed twice, or left no file|Read the agent's message in its sub-session. If it is a balance or quota error ("insufficient balance"), top up or wait, then restart.|
|Setup: slides and exams cannot be told apart|Re-zip your copy with a `slides/` folder and an `exams/` folder, and start again with a new course name.|
|Setup: the `02\_split\_items` test finds 0 items, or the points do not add up|Choose the correction it offers (part labels, points, question header, page furniture). If no setting fits, the format needs a code change: stop, and do not let the agent try values.|
|"Permission denied"|That is a gap in what we wrote, not a reason to give more rights. Note the action it wanted and stop.|
|The computer slept, OpenCode closed, or the session hit its step limit|Restart as above; nothing is lost.|
|A course with that name already exists (with a zip)|Use another name, or drop the zip to continue the existing course.|

After a stop, commit before the restart (`git add -A`, `git commit`), so anything the next attempt changes shows in git. For a full record, export each session (or the OpenCode database) to `logs/sessions/`.

## 4\. With hand labels (optional, more careful)

Answer **Yes** at setup. The run then pauses three times for work you do by hand, with no AI, following `codebook.md` (labels) and `coverage.md` (coverage):

1. **At setup:** fill `hand/hand\_labels\_exam.csv` (type, difficulty, needs\_figure for each item), and copy `hand/check\_items.csv` to `hand/check\_items\_me.csv` and fill the same columns.
2. **After the cards:** fill `hand/hand\_labels\_cards\_me.csv` for the card sample.
3. **After the shortlist:** for each sampled item, judge full, partial or none, and the card ids, in `hand/hand\_coverage\_items\_me.csv`.

At each pause the coordinator names the files and stops; when they are filled, restart as in section 3. `src/00\_check\_hand.py` checks that every row is filled before the run goes on. With Data 100's sample sizes (120 + 20 exam items, 80 cards, 30 coverage items) this takes about 1.5–2 hours.

Limits: this mode has been run end to end on Data 100 only. The sample sizes are set in `config.json` → `samples` and are Data 100's; on a smaller course (QST101 has 48 exam items) they are larger than the course, so drawing the samples will fail. Check them before choosing Yes.

## 5\. Without the coordinator: `run\_all.py`

```
uv run python run\_all.py --course data100 --from-raw
```

31 steps in the order of plan.md "Pipeline". Script steps run by themselves; at each agent or hand step it checks whether that step's files exist, and stops with a message if not (the agent steps are then run by hand: `/label <path>` and `/examine <path>` in a session with the `runner` agent, one per message). Sampling scripts (02b, 02c, 03b, 03h) never run twice, so a rerun cannot overwrite a hand-labelled sample. `--list` prints the steps. Tested on 12/02/2026 on a copy with the PDFs: every file in `derived/` and `results/` came out byte-identical.

## 6\. The courses in this repository

|Folder|What it is|
|-|-|
|`courses/data100/`|Run 1, the main study (UC Berkeley Data 100), with my hand labels; `runs/run2/` is run 2; `runs/full/` is V2-A2 (the one command on the finished course, no new model calls)|
|`courses/qst101b/`|V2-B: a synthetic course made with ChatGPT in a different format, run end to end; scored against its answer key in `results/key\_comparison.md`|
|`courses/data100\_run3/`|Run 3: Data 100 from zero with the one command; stopped at stage 22 by a pre-set rule (logs/agent\_choices.md)|
|`courses/qst101\_run4/`|Run 4: QST101 with a larger model (DeepSeek V4 Pro) for the three agents; the model lines are on the git branch `strong-model`|

The raw PDFs are not in git (`courses/\*/raw/` is ignored); `courses/data100/README.md` says where they come from, and each `sources\_hashes.csv` lets you check you have the same files.

## 7\. Settings for a new course (`courses/<course>/course.json`)

The coordinator proposes these at setup; this table is for reading or correcting them.

|Key|What it sets|Data 100|QST101|
|-|-|-|-|
|`course.name`, `course.raw\_dir`|name, and the raw folder inside the course|`Data 100`, `raw`|the name confirmed at setup, `raw`|
|`course.slides\_dir`|the slide folder under `raw\_dir`|`slides`|`slides`|
|`course.exams`|one entry per exam id: `question` and `solutions` PDF, relative to `raw\_dir`|6 exams|3 exams|
|`exam\_format.part\_label`|regex for a part label: a named group `label`, or exactly one group|`\\(\\s\*(?P<label>\[A-Za-z]+)\\s\*\\)`|`\\((\[a-z])\\)`|
|`exam\_format.point\_tag`|regex for the points after a part label (group `points` or one group); `null` if none|`\[N Pts]` form|`(N points)` form|
|`exam\_format.default\_points`|points per part when `point\_tag` is `null`|`1`|`1`|
|`exam\_format.answer\_style`, `answer\_marker`|`red`, or `text` with the marker before each answer|`red`, `Solution:`|`text`, `Answer:`|
|`exam\_format.stated\_total`|regex for the paper's stated total, or `null`|"consists of N points"|"Total: N points"|
|`exam\_format.question\_header`|optional: regex for a question header without points; group 1 = question number|not set (headers carry points)|`^\\s\*(\\d{1,2})\\.\\s+\\S`|
|`exam\_format.page\_furniture`|optional: regex for running heads and footers to drop|not set|the QST 101 head and "Page N / M"|
|`exam\_ids`, `exam\_order`|optional: exam ids, and the order items.csv is written in|set|not set|
|`ignored\_pdfs`, `card\_rule\_version`, `session\_logs`|optional: PDFs to skip; the card-rule version; the session-log folder for 10|—|`card\_rule\_version`|

`config.json` holds the study design shared by all courses (batch sizes, samples, seeds, memory rates, placebo count); `plan.md` holds the decision bars. No script holds a course's counts: every expected count comes from the files or the config.

## 8\. The fingerprint check

`src/00\_snapshot.py` fingerprints every file except `.git/`, `.venv/` and `\_\_pycache\_\_/`. The coordinator runs it after every stage; by hand:

```
uv run python src/00\_snapshot.py --write before.txt
uv run python src/00\_snapshot.py --write after.txt
uv run python src/00\_snapshot.py --compare before.txt after.txt --course data100
```

It lists any file changed, added or removed outside `courses/data100/` and exits 1 if there is one. OpenCode permissions cannot be limited to one course per run, so this check is what keeps a run inside its course.

## Known limits

* The model can copy an id wrongly (a label id, or a card from another item's 15). The hard checks catch it every time, but one case repeated on rerun and stopped run 3 (mistakes.md #29, #50–#52). The design fix (each agent checks its own file with the same hard checks before reporting) is not built.
* The examiner sees only each item's 15 TF-IDF-shortlisted cards; a right card outside them counts as not covered.
* Flat zips, scanned PDFs, exams without a solutions file and answers marked only by bold text are not supported.
* The hand-label mode is tested on Data 100 only (section 4).

