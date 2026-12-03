# Run full — qst101_run4 — attempt_1

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/qst101_run4/runs/full/attempt_1/before.txt` | 1215 files | model DeepSeek V4.1 Flash 1017; `before.txt` written | ran |
| 1 `01_convert` | `uv run python src/01_convert.py --course qst101_run4` | 11 rows; 5 slide + 6 exam PDFs; SHA 11/11 match | pass; compare PASS | ran |
| 2 `01b_lectures` | `uv run python src/01b_lectures.py --course qst101_run4` | 5 rows, L01–L05 sorted | pass; compare PASS | ran |
| 3 `02_split_items` | `uv run python src/02_split_items.py --course qst101_run4` | 48 rows; 3 exams × 16; points+honor 180 = stated 180 | pass; compare PASS | ran |
| 4 `02b_sample` | — | hand labels no | skipped | skipped |
| 5 `02c_sample_check` | — | hand labels no | skipped | skipped |
| 6 hand exam check | — | hand labels no | skipped | skipped |
| 7 card writer, first pass | one call per lecture (L01 first) | 0 of 5 card files | FAIL: two L01 calls both reported "Insufficient balance"; error type Design (billing on the agent model, not data or code) | ran |

## Choices plan.md does not fix

1. Setup (2.2–2.3): `course.json` field layout, because the skill names the fields but not the file's shape. Used one nested `course` object holding `name`, `raw_dir`, `slides_dir`, `exams` (id → `question`/`solutions`), `exam_ids`, `exam_order`, `exam_format`, `card_rule_version`; 01_convert accepted `course.exams` and `course.exam_format.answer_style`.
2. Setup (2.3): exam ids are the years `2023`, `2024`, `2025`, and the round order is year order (2023 held out first), the order a reader of the three papers would use; the plan does not fix ids or order for this course.
3. Setup (2.3): part label anchored at line start, `^\s*\((?P<label>[a-d])\)`, so that `(a)` inside a sentence (e.g. "the mass found in (a)") is not a part; point tag `\((?P<points>\d+) points?\)`; question header `^\s*(\d{1,2})\.\s+\S`; page furniture for the `QST 101 / YYYY ...` running head and `Page N / M` footer. All confirmed by the user in the setup question.
4. Setup (2.5): hand labels recorded as `no` from plan.md's Runs 4 and 5 rule (fixed 12/03/2026, hand labels No), not from the setup question; `00_check_hand --summary` shows all four hand files missing.

## Stop

Stage 7, card writer first pass. The first call for L01 and its one allowed retry both came back with:

> Insufficient balance. This request is pay-as-you-go, billed to OpenCode Models credits. Top up at https://opencode.ai/console/org_01M8J13QDDTGV9H57AAH7Q6MMT/billing?credits=1. OpenCode Go covers only requests to the OpenCode Go provider.

No card file was written (`derived/cards/` does not exist). A second failure of an agent call is a stop (run-pipeline-full section 6). Nothing was fixed, no model or agent file was changed, and `attempt_1` stays for the next attempt.

State at the stop: course `qst101_run4`, new from `C:\Users\ogguo\Downloads\QST101_folders.zip` (11 PDFs: 5 slides, 3 exams + 3 solutions); `course.json` confirmed by the user in setup; hand labels No; stages 0–3 ran and passed, stages 4–6 skipped (hand labels No), stages 8–30 not reached; 08 not run; R1, R2, R2.b, R3, R4 not judged; no figures.

Permission denials seen during setup, reported and not worked around: `read` of the `courses/` directory listing, `RUN.md`, `README.md`, `mistakes.md` and `src/02_split_items.py`; a shell `Get-Item` on the zip (not in the allowlist). The setup then used the survey output, `plan.md`, `config.json`, the course folder and the scripts' own printed errors; none of the denied files' contents were obtained by another route.

