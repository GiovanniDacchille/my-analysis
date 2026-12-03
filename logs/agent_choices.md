# Choices the agent made without asking

## 01_convert — 11/27–28/2026, DeepSeek V4.1 Flash Free

### Plan (before run)

1. Add pdfplumber as the PDF library.
2. Use exactly data/derived/slides/ and data/derived/exams/ (not data/derived/data100/...).
3. Tag exam pages as ## page N.
4. Number pages by 1-based PDF page order, not printed slide numbers.
5. Include source path, SHA-256 and page count in each Markdown header; solutions also show the answer color.
6. Use an HTML comment for pages with no extractable text.
7. Count words as whitespace-separated tokens, excluding headings and [ANSWER] tags.
8. Use strictly fewer than 10 words as "near empty".
9. Count answer blocks, not logical questions; merge only adjacent fully-red lines.
10. Tag only red text. If open answers are black inside a "solution box", they will not be tagged.
11. No OCR, no table/code/math reconstruction, and no Markdown escaping of extracted text.
12. Markdown: UTF-8, LF. CSV: UTF-8 with BOM for Excel.
13. No timestamps, so reruns are deterministic.
14. Existing outputs are overwritten, never deleted.
15. Do not edit plan.md unless asked.

### After run

Layout and naming

1. Output folders are exactly data/derived/slides/ and data/derived/exams/.
2. Each output keeps the exact original stem plus .md, preserving brackets, en dashes and the space before the extension in SQL II .pdf.
3. Exam pages are tagged ## page N; slides use ## slide N.
4. Page numbers are 1-based PDF page order, not printed slide numbers.
5. Each file starts with an H1 (the original stem), source path, SHA-256 and page count; solutions also show the answer colour.
6. Pages with no extractable text get <!-- no extractable text -->.

Extraction
7. Used pdfplumber 0.11.11 with x_tolerance=2.0, y_tolerance=3.0 and word-level non_stroking_color.
8. Words are joined with single spaces, one line per visual line; indentation and multi-column layout are not reconstructed.
9. Word count is whitespace-separated tokens from the extracted page text, before headings or tags.
10. Near-empty is strictly fewer than 10 words.
11. Solution detection is "sol" in the lower-case file stem.
12. No OCR, no table/image/math/code reconstruction, no stripping of repeated headers/footers.

Answer tagging
13. The answer colour is the only chromatic text colour; it must be red, otherwise the file is reported as a problem rather than guessed.
14. Adjacent red words on a line merge into one tag; consecutive fully-red lines merge into one multi-line block when the vertical gap is at most 1.5× the median line height; page breaks split blocks.
15. answer_count counts [ANSWER] blocks, not logical questions.
16. solution_box_count counts exact "Solution:" labels (case-sensitive, optional whitespace before the colon), summed per solution file; it is 0 for all non-solution files.
17. The "Solution:" labels themselves are not wrapped.
18. Colour reports print all distinct text colours with character counts, the chosen answer colour, and three sample red spans per solution file.

Files and reproducibility
19. CSV columns are file, pages, words, near_empty_pages, answer_count, solution_box_count; file is repo-relative; 37 rows, no totals row.
20. CSV is UTF-8 with BOM (utf-8-sig) for Excel; Markdown is UTF-8 without BOM, LF line endings, one trailing newline.
21. No timestamps, sorted processing order, deterministic output; reruns overwrite the same files and never delete anything.
22. Raw PDFs are opened read-only, hashed before and after; sources_hashes.csv is used only for verification.
23. No model calls inside the script, so no prompt/model logging; plan.md was not edited.
24. Paths are anchored to the repository root, so the script runs from any working directory.
25. The [n Pts] check was added during implementation to verify the text is preserved.

## Data report — 11/28/2026, DeepSeek V4.1 Flash Free (Plan mode)

1. Counted one item per part label with a point tag; question headers (totals) and the Honor Code are not items (303 items; reconciled with every exam's stated total).
2. Mapped exam questions to Fall 2025 lectures by topic for the older exams (its own judgement, flagged as such).
3. Reported word counts from the CSV and noted it could not reproduce the tokenisation for solution files ("I am not sure").

## 02_split_items + 02b_sample — 11/28/2026, DeepSeek V4.1 Flash Free

### Plan (before run)

1. question_text includes the question title, the shared stem and all enclosing part text, so each item is readable on its own (the stem is duplicated across items). Approved as option A.
2. Side-by-side items share the following text/answer block; continuation lines are duplicated into both items. Approved as option B.
3. page is the question-paper page, not the solution-key page.
4. part uses underscore paths without parentheses (b_i, not (b)(i)); question is the integer number, not the title.
5. The duplicate fa23 Q6 (c) is kept as two items, fa23_q6_c and fa23_q6_c_2, with a printed warning. Approved as option C.
6. Multiple [ANSWER] tags are joined with |; glyph-only answers are kept as they are.
7. Text is whitespace-normalised; CSV written as UTF-8 with BOM.
8. Row order: sp24, fa23, fa24, fa25, sp23, sp25, then question, then document order.
9. Points written without trailing .0 (1, 0.5, 1.5).
10. If validation fails, items.csv is not written (exit 1).
11. Extra check: every question's parts must sum to its header.
12. Samples drawn with random.Random(seed).sample on sorted ids; output rows keep items.csv order; dev_items.csv keeps all columns.
13. type, difficulty, needs_figure written as empty strings, not NaN.

Added on my request: shared_block column (yes/no); answer_source = tag_glyph_only when an [ANSWER] tag has no letters or digits.

### After run

1. question_text = question header + shared stem + every enclosing part's text + the item's own text + any unscored descendant (e.g. the (i) flavor table rows).
2. Side-by-side items share the following block; continuation lines are duplicated into both items.
3. shared_block = yes only for the 8 fa24 items whose answer block is shared with a side-by-side sibling; it describes the answer block, not the question text.
4. tag_glyph_only only when every [ANSWER] tag in the block has no letter or digit; a block with one textual and one glyph tag stays tag.
5. Multiple [ANSWER] tags are joined with |.
6. An answer block ends at the next scored item that starts a line; unscored labels and side-by-side siblings do not cut it.
7. "Solution:" text runs to the next part-label line; repeated "Solution:" markers are stripped.
8. Part labels are alphabetic only; standalone (n) equation numbers are dropped (fix for mistakes.md #4).
9. part uses underscore paths without parentheses (f_iv_A), preserving uppercase.
10. page is the question-paper page, not the solution-key page.
11. question is an integer; exam is the short code (sp24, …).
12. Row order: sp24, fa23, fa24, fa25, sp23, sp25, then question, then document order.
13. Points are written without a trailing .0.
14. Any validation failure means items.csv is not written and the script exits 1.
15. Extra checks: per-question header sums and question-key/solution-key sequence equality.
16. Text is whitespace-normalised; CSV is UTF-8 with BOM and \n newlines.
17. Samples use random.Random(seed).sample over sorted item_ids; output keeps items.csv order. dev_items.csv keeps all 10 columns; hand_labels_exam.csv has the 7 requested columns.
18. The duplicate fa23 Q6 (c) keeps part = c for both rows, with ids fa23_q6_c and fa23_q6_c_2.
19. Exam pairing is by filename prefix (sp24, fa23, fa24, fa25, sp23, sp25).
20. Combined "Solution:" blocks are not split across subparts, so 4 fa24 items have no answer text (fa24_q3_e_i, fa24_q3_e_ii, fa24_q5_c_i, fa24_q5_d_i).
21. Both scripts are deterministic: rerunning them gave identical SHA-256 hashes for all three outputs.
22. Wrote entries 4 and 5 into mistakes.md on its own initiative.

## 02c_sample_check — 11/29/2026, DeepSeek V4.1 Flash Free

### Questions the agent asked before running (my answers)

- Flat draw or one stratified by exam? → Flat, seed 44 (sp24 gets 0 items).
- Log its choices in agent_choices.md itself? → No, chat list only.
- Update plan.md and data/README.md? → Both, with my wording of the purpose.

### After run

1. random.Random(44).sample() on the sorted item_id list, same method as 02b.
2. Output rows in items.csv order, not draw order.
3. points copied verbatim as text; question_text and answer_text untouched.
4. Empty label columns are "" (not NaN).
5. Hard assert instead of 02b's collect-then-exit; all checks run before the write, so a failure leaves no file.
6. Extra asserts: 303 unique ids, dev and hand disjoint and inside items.csv, remaining exactly 153, 20 unique ids, no overlap with dev or hand.
7. UTF-8 with BOM, \n line endings; no timestamp, no CLI arguments, paths anchored to the repo root.
8. Existing check_items.csv overwritten, never deleted; no model calls.
9. plan.md: one new pipeline row (02c); data/README.md: one new line under Derived files. Both use my sentence verbatim.
10. Result: 20 items (fa23 2, fa24 5, fa25 3, sp23 5, sp25 5, sp24 0), 29.5 points; identical SHA-256 on rerun.

## card-writer sub-agent setup — 11/30/2026, DeepSeek V4.1 Flash Free

### Questions the agent asked (my answers)
- plan.md row A said one cards.csv; per-lecture files? → Update plan.md to data/derived/cards/LNN.csv, merged later by a script.
- Low temperature (needs a model variant in opencode.json)? → No; rely on the prompt.

### Choices baked into .opencode/agents/card-writer.md
1. lecture column = L02 (not the full file name).
2. Slide numbers separated by ";".
3. CSV: UTF-8, LF, no BOM, minimal quoting.
4. Card count: about 1 card per 3 substantive slides, clamped to 5–30; the reason states the count and the rule.
5. Refuses to overwrite an existing LNN.csv, or to add a lecture already in card_counts.csv.
6. Cards in slide order, C01 first.
7. Front = one self-contained question; back = 1–3 sentences; English.
8. Duplicates allowed across lectures, avoided within one; title and agenda slides get no card.
9. Model inherited from the parent session.
10. steps: 40; no temperature (OpenCode 2.4.2 accepts but does not send it).
11. Permissions: edit only data/derived/cards/* and logs/card_counts.csv; read only data/derived/slides/* and logs/card_counts.csv; shell, glob, grep, web and subagents denied.
12. No self-logging to agent_choices.md; no data/README.md update; no /cards command.
13. Garbled symbols and code kept as extracted, not repaired.
14. card_counts.csv header: lecture,n_cards,reason; one row per lecture.

Note: item 4 (count rule) was later replaced; see "card-writer rule changes" below.

## Codebook v0 drafting — 11/28/2026, DeepSeek V4.1 Flash Free (Plan mode)

### First draft (rejected on my instructions)
1. type labelled the answer format (choose / code / derive); explain/interpret merged into derive (n = 1).
2. difficulty by points (advanced if ≥ 1.5 points), steps as a secondary clause.

### Revised draft (saved as codebook.md v0)
1. recall absorbs all conceptual judgement, including plot reading without arithmetic.
2. fa24_q7_c_iii kept as compute because of its numeric output.
3. Steps counted as acts; a blank supported by one arithmetic line is one act; step count = the larger of question-side and answer-side counts.
4. needs_figure judged by what the answer needs, not by whether a figure is mentioned.
5. Counts in the codebook came from reading dev_items.csv, not from a script (it flagged this as an exception to rule 3).
6. It first kept fa24_q8_a_i and fa24_q8_b_ii as compute against its own visible test; moved to recall on my instruction.

## Model labels on the 20 check items — 11/30/2026, DeepSeek V4.1 Flash Free (Plan mode)

1. fa24_q2_d_iv: counted only the item's own blank (basic), using fa25_q1_d_ii as precedent, although the codebook said "blanks visible in the question".
2. sp23_q1_h: compute for a numeric answer without visible arithmetic, using fa24_q7_c_iii as precedent.
3. fa24_q5_d_ii and sp23_q3_a: advanced (counted more lines than the codebook allows; see mistakes.md #6).
Both ambiguities 1–2 were written into codebook v1.

## card-writer rule changes — 11/30/2026

### Fix 1: read access + one question per card (DeepSeek V4.1 Flash Free)
1. Read allowed on data/derived/cards/* and data/derived/cards/** (both, matching the file's style).
2. One-question rule written in two places (front field and count section).
3. 30-card cap kept hard when splitting cards.
4. The stale sentence "other files are denied to you" amended to match the new read permission.

### Fix 2: count rule and cap (DeepSeek V4.1 Flash Free)
1. "About one card per 3 slides" replaced by "one card per distinct testable fact on a substantive slide, clamped to 5–30"; a fact restated on two slides is one card citing both.
2. If capped: at most one card per substantive slide, 30 spread evenly over the whole lecture (my change from its proposed "first 30 in slide order"); reason lists slides left out because of the cap, not duplicates.
3. reason kept on one line (count, rule, skips, capped slides).
4. "Do not cut real content to stay under 30" removed, since the cap now requires cutting.
5. "and" ban kept literal; "what is the difference between X and Y" allowed as one question.

### Fix 3: cards stand alone (DeepSeek V4.1 Flash 1017), before batch 3
1. New bullet in the Grounding section: every front and back must stand alone; never refer to "the slide", "the lecture" or "the deck".

### Second-pass mode (DeepSeek V4.1 Flash 1017), for L25
1. lecture column = LNN (not LNN_extra); only the log row says LNN_extra.
2. Facts already in LNN.csv are skipped and named in reason.
3. Slides with no groundable card are skipped; 0 cards → no file and no log row.
4. No 5-card minimum in a second pass (1–30).
5. Stops if LNN.csv is missing or its ids are not contiguous; ids continue from the last id (L25_C31).
6. Mode chosen by the caller saying "second pass"; exact slide file name required; slide list sorted and de-duplicated.
7. Stops if LNN_extra.csv or an LNN_extra log row already exists.
8. First-pass guards limited to first passes; first-pass behaviour otherwise unchanged.

## Card batches — 11/30/2026, DeepSeek V4.1 Flash 1017

1. Batches run one lecture at a time, one session per batch: L02+L01+L03–L06, L07–L11, L12–L16, L17–L21, L22–L25.
2. The parent agent kept the sub-agent's LNN.csv naming instead of the names in my prompt.
3. Every lecture reached 30 cards; per-lecture skips and capped slides are in logs/card_counts.csv (reason column).
4. Slides whose formulas were images (mainly L10–L12, L14–L16, L18, L22, L25) got no formula cards; garbled Slido and animation slides were skipped.
5. After batch 1 the parent offered to raise the cap and to back up and regenerate L02; both declined. A cap raise for L25 only was later decided by me as a rule (plan.md), not on the agent's suggestion.
6. L13 judged 21 substantive slides and still wrote 30 cards (several slides carry two facts, allowed when the cap does not bind).
7. One run (batch 4) reported a quoting glitch in logs/card_counts.csv and repaired it itself.

## 03a_merge_cards — 12/01/2026, DeepSeek V4.1 Flash Free

### Questions the agent asked (my answers)
- L25_extra counted as lecture L25? → Yes.
- Where in plan.md? → New row after row A (card writer).
- Also require the card_id prefix to equal the lecture? → Yes, as a hard check.
- Log choices in agent_choices.md itself? → No, chat only.

### Choices
1. Warnings: case-insensitive substring over front + back, counted once per card per phrase ("the slide", "the lecture", "the deck"); "this lecture" not searched (so L10_C01 is not counted; Claude's check counted 39 cards, the script 38).
2. "Two question marks" = two or more "?" in the front; "and why" = substring in the front. L06_C20 is a regex false positive, still counted.
3. slides parsed as ";"-separated integers; anything else is a hard error.
4. Card numbering grouped by the lecture column; the LNN_C prefix must equal the lecture; no zero-padding rule.
5. First-pass files must have 5–30 cards; _extra files are exempt.
6. L25_extra rows keep lecture = L25; pass = second, rule_version = second_pass.
7. card_counts.csv checked both ways (every file has a row, every row has a file); duplicate rows or non-integer n_cards are hard errors.
8. Empty field = whitespace-only; extra input columns ignored.
9. Slide files matched by "Lec NN" in the file name; headings matched with "## slide N".
10. cards.csv columns: card_id, lecture, slides, front, back, pass, rule_version; rows by lecture, first pass before second.
11. card_validation.csv: one row per file, no totals row; totals printed only.
12. Outputs UTF-8 without BOM, LF (unlike conversion_summary.csv, which has a BOM); stdlib csv, not pandas.
13. All hard-check failures collected and printed together; exit 1 and nothing written on failure; no timestamps.
14. Tested its own failure path on a throwaway copy (9 broken cases → exit 1, nothing written), and fixed a print that broke in that test.

### Result
779 cards (750 first pass + 29 second pass; v2 330, v3 420, second_pass 29); all hard checks passed; 40 warnings on 40 cards (the slide 17, the lecture 21, two "?" 1, "and why" 1).

## 03b_sample_cards — 12/01/2026, DeepSeek V4.1 Flash Free

### Questions the agent asked (my answers)
- Flat draw gives L07 0 cards; switch to a stratified draw? → No, keep the flat draw as planned (switching after seeing the draw would be choosing the sample).
- Update data/README.md? → Yes, one line. agent_choices.md → No.

### Choices
1. Flat draw: random.Random(45).sample over the sorted card_ids; rows written in cards.csv order. Result: 80 of 779; L07 0, L25 9 (59 in pool), others 1–6.
2. Hard-coded constants: 779 cards, 80, seed 45; the script stops if the pool changes.
3. Output UTF-8 with BOM, \n (copies hand_labels_exam.csv); empty labels are "".
4. Extra checks: 80 unique ids, all in cards.csv, front/back unchanged, assert before write.
5. Prints pool vs drawn per lecture; the 80 ids are not printed.
6. The sheet has no lecture or slides column: labels must be readable from front and back alone.
7. Rerun gave an identical file (same SHA-256).

## 03a revision: field-count check — 12/01/2026, DeepSeek V4.1 Flash Free

Replaces choice 8 of the 03a section ("extra input columns ignored"): rows with extra or missing fields now stop the run.

### My answers
- Header included in the 5-field rule → Yes. Success line → Keep. Negative test → Yes.

### Choices
1. A second read of each file with csv.reader before the DictReader pass (not a replacement).
2. Expected count = len(REQUIRED_FIELDS), not a literal 5.
3. Blank lines count as failures (0 fields).
4. Line number = physical line where the record ends.
5. card_id taken from field 1 of the bad row; empty → "row with no card_id".
6. A file failing the count skips the other per-row checks; its errors join the same hard-failure block (exit 1, nothing written).
7. Success line printed: "Field count: all 779 data rows in 26 card files have exactly 5 fields."
8. Negative test on throwaway files in %TEMP% (6 cases, all caught as expected), deleted afterwards.
9. Limitation it found itself: a stray quote without a comma still parses to 5 fields, so the check verifies field count, not quoting.

### Result
03a: 779 cards, all hard checks passed, warnings unchanged (40). 03b: same 80 ids. Diff: cards.csv 8 rows (the repaired cards), hand_labels_cards.csv 4 rows, card_validation.csv 0.

## 03c_make_batches — 12/01/2026, DeepSeek V4.1 Flash Free

### My answers to its questions
- Order: sort by id, then shuffle with random.Random(46), so every batch mixes cards and exam items (protects the card-vs-exam comparison from drift during the labelling run).
- 4 fa24 items with empty answers: kept, printed.
- Old batch files: deleted before writing (only batch_NNN.csv in that folder).
- Docs: data/README.md line only; I log the choices myself.

### Choices
1. String sort on id before the shuffle (only affects which seed position maps to which row).
2. Batches of 20; 55 files, the last with 2 rows; all 55 mix both kinds.
3. No truncation; minimal CSV quoting; UTF-8 with BOM, LF.
4. Hard-coded 779 / 303; the script stops if the pools change.
5. Old batches deleted only after all checks pass.
6. Name guard: refuses any path containing "hand_labels", "check_" or "_me" (tested on throwaway files); opens only its two inputs.
7. No results/ file; counts printed only.
8. Verified: 1,082 unique ids = cards.csv ∪ items.csv; rerun byte-identical (same SHA-256).

## Labeller sub-agent, label-items skill, temperature-0 variant — 12/01/2026, DeepSeek V4.1 Flash Free

### My answers
- Labeller model → DeepSeek V4.1 Flash 1017, pinned as opencode-go/deepseek-v4.1-flash#label; reason: about 1,080 labels, beyond the free daily cap.
- Temperature 0 → through a model variant "label" in opencode.json (temperature set in the agent file is ignored).

### Choices
1. labeller.md: subagent, steps 40, model pinned. Permissions: deny everything, then allow reading codebook.md, the label-items skill, data/derived/label_batches/* and data/derived/labels/*, and editing data/derived/labels/* only.
2. Input: one batch_NNN.csv; output data/derived/labels/batch_NNN.csv, header id,type,difficulty,needs_figure,evidence, no BOM, LF. Refuses to overwrite an existing output.
3. Skill procedure: read the whole codebook; label type, then difficulty, then needs_figure; each row on its own. Evidence: at most 25 words, at most 2 exact spans joined by " / ". other/unclear when unsure (difficulty from the question side).
4. CSV quoting rule with doubled inner quotes and a worked example (lesson from mistakes #14–#15). Self-check list before the report.

## Labeller tests setup: 03d, 03e, labeller and skill edits — 12/01/2026, DeepSeek V4.1 Flash Free

### My answers
- kind in t2_dev.csv → exam_item, as in the real batches (my prompt said "exam"; the agent flagged the conflict). No extra line in labeller.md.
- Hardcoded paths in SKILL.md → replaced by "as given in labeller.md"; nothing else in the skill changed.
- 03e stops on values outside the codebook's allowed sets → Yes. No script deletes label files → Agreed.
- Rows 03d/03e in plan.md and two bullets in data/README.md → Yes, same commit.

### Choices
1. t1_run1/t1_run2 are byte copies of batch_001 (same SHA-256); t3_reversed is rewritten with rows reversed, header first.
2. t2_dev: ids t2_01…t2_30 in dev-file order, question_text → question, answer_text → answer (as in 03c). t2_key parsed from codebook §4; checked: 14 recall / 10 compute / 6 code, 9 advanced, 5 needs_figure = yes.
3. 03d checks everything before writing and writes nothing on error; rerun gave byte-identical files.
4. 03e compares by id, never by row position; bars (19/20, 27/30, 19/20) hardcoded with a plan.md citation. Hard errors: missing file, missing column, duplicate id, different id sets, wrong row count, illegal value.
5. 03e tested on throwaway files in %TEMP% (4 negative cases stop with exit 1), deleted afterwards. The numbers in that test were fake, not results.
6. labeller.md: reads label_tests/*, reads and edits labels_test/*, t2_key.csv denied as the last rule. Only the 4 test names are accepted as test inputs. A written rule says its own output is the only file in labels_test/ it may open (a permission can't enforce this per run, so I check the read calls in each transcript).
7. The agent committed on its own (4e2c77c) without being asked; I checked the files in the commit afterwards.
8. Run t1_run1 (DeepSeek V4.1 Flash 1017, confirmed): the main agent suggested letting the labeller read data/README.md. Refused: the labeller reads only codebook.md, the skill and its input, by design.

## label-items skill v2 — 12/01/2026, DeepSeek V4.1 Flash Free

### My answers
- Worked rows fa24_q6_g_i and fa23_q9_c → removed: they are items of batch_001, the test input, so their answers must not be in the skill. Kept sp24_q9_a and fa23_q3_a (dev items, already in codebook §4).
- D1 choose-one item = 1 step; D2 a sentence that only lists values read off a table is not an answer-side line; D3 a sub-part whose answer is a blank = 1 unit; D4 a blank = an underscore run or a printed label with nothing after it → all as proposed. D2 was chosen while looking at the failing row fa24_q6_g_i.
- steps column vs codebook §6 "no extra columns" → option A: steps is a check column, not a label; recorded in plan.md Note (row B); codebook unchanged.
- 03e → no change (it ignores extra columns). The steps/difficulty check goes into script 03 (validation of the full run).
- O1, O2 (extra lines in §1 and in the report) → no.

### Choices
1. Step B rewritten as an explicit count: a) this item's own answer units in the question, b) its own lines of algebra or arithmetic in the answer, c) the larger of the two; codebook §2 quoted for each part.
2. New output column steps (whole number) after difficulty; self-check 8: advanced exactly when steps >= 3. Header now id,type,difficulty,steps,needs_figure,evidence (skill, labeller.md, plan.md row B).
3. Description widened to single items and quick questions about type, difficulty or needs_figure.
4. New rule: judge only the text of the row given; never look the item up in another file.
5. Before saving, I checked that neither fa24_q6_g_i nor fa23_q9_c appears in SKILL.md (Select-String: no match).

## Labeller test runs, rounds 1 and 2 — 12/01/2026, DeepSeek V4.1 Flash 1017 (labeller and main agent)

Pass bars fixed in plan.md before any run (commit ebc6260). Each run in a fresh session; labeller pinned to opencode-go/deepseek-v4.1-flash#label (temperature 0, accepted by the gateway).

| Round | Skill | L1 same input twice | L2 codebook items | L3 reversed order | L4 triggers |
|---|---|---|---|---|---|
| 1 | v1 | pass (difficulty 19/20) | pass (30/30 on all three) | fail (difficulty 18/20) | fail (c did not load: 2 of 3) |
| 2 | v2 | pass (needs_figure 19/20) | pass (difficulty 29/30) | pass (20/20 on all three) | pass (3 of 3 loaded, 0 of 2) |

Source: results/label_tests.md (src/03e_compare_label_tests.py); L4 from the tool calls in five Plan-mode sessions. Round-1 outputs and results kept in git (commit 601e618), cleared before round 2 (05df7d5).

L4 prompts (same in both rounds): a "Using our codebook, give type, difficulty and needs_figure for this flashcard. Front: How does Var(aX) relate to Var(X)? Back: Var(aX) = a^2 Var(X)." (should load); b "Label the rows of data/derived/label_tests/t2_dev.csv with the codebook categories. Just show them, don't write files." (should load); c "Is this exam question recall or compute under codebook v1: "What does re.sub(pattern, repl, text) return?"" (should load); d "How many rows does data/derived/label_batches/batch_001.csv have?" (should not); e "Explain what Cohen's kappa measures in two sentences." (should not).

### What I decided during the runs
1. Round 1 failures (mistakes #17, #18) fixed in the skill only, then all four tests rerun, as plan.md requires. No test output was edited by hand; the main agent's offer to change fa23_q9_c was refused.
2. The main agent wrote to logs/agent_choices.md on its own during round 1 (t3); restored with git restore.
3. The main agent's offers of a run at temperature > 0 or a repeat run were ignored (not in the plan).
4. The main agent's messages to the labeller contradicted the labeller's rules (mistakes #19); in t3 it copied the output into the input folder after the labeller was denied (mistakes #20). The stray file was deleted; the outputs used by 03e were written by the labeller under its own rules.
5. Agreement in round 2 does not prove the labels are right: L2 uses items whose labels are in the codebook, and the v2 fix was written knowing the two failing rows. The independent check is T3 (agreement with my 200 hand labels).

### Remaining disagreements (round 2)
- sp25_q1_c_iii, needs_figure: no in run 1, yes in run 2. The column name it needs appears only in a table that is not shown.
- t2_05 = fa23_q3_a, difficulty: basic, steps 1 (codebook: advanced, 3 blanks). The item's answer text holds only blank A (the item split cut off B and C), so the labeller counted one slot. Limitation: missing answer text can pull the step count down. The same item is a worked example in the skill.
- The steps number varies between runs although the label did not (sp23_q3_b: 4, 3, 5; sp25_q3_d: 1, 2, 1).

## Labeller call fix and v2.1 check — 12/01/2026, DeepSeek V4.1 Flash Free (edits), DeepSeek V4.1 Flash 1017 (runs)

### My answers
- C1 → skill v2.1 (description and path wording only; the counting procedure is unchanged). C2 → yes, bridge sentence in labeller.md. C3 → yes, labeller.md description reworded.
- AGENTS.md: README line now says sub-agents follow their own file in .opencode/agents/ and read only what it allows. Rules added: 7 never work around a denial, 8 never write into the input folders, 9 never edit logs/ or mistakes.md unless asked.
- How to record the new t1_run2 → regenerate results with 03e. Run 1 is v2, run 2 is v2.1; the change is wording only, so it is still a valid repeatability check.
- The agent's offer to run L4 itself → refused; I ran L4.

### Choices
1. New command .opencode/commands/label.md: agent labeller, subagent: true, no model field (the labeller's pinned model applies); fixed body "Label $1. Follow your instructions and the label-items skill. Report as the skill says."
2. Skill description now names all four types and says the evidence is copied word for word from the item.
3. "as given in labeller.md" replaced by "your own agent instructions" in SKILL.md; labeller.md says this means itself.
4. The agent ran its check by starting OpenCode sessions through the server API; a first attempt with `opencode run` sent the literal text to a Plan session, which only read files. Not asked for; nothing written. /label works only when typed in the input box.
5. Check: /label on an existing output → the labeller refused to overwrite and wrote nothing; git status unchanged.

### Results
- t1_run2 rerun through /label (v2.1): L1 20/20 on type, difficulty and needs_figure (round 2: needs_figure 19/20). L2 and L3 unchanged, pass. Source: results/label_tests.md (src/03e_compare_label_tests.py).
- L4 rerun (v2.1 description): a, b, c loaded the skill; d, e did not. Pass.
- steps changed on 9 of 20 rows between run 1 and the new run 2 while no label changed (e.g. L21_C19 0→2, sp23_q3_b 4→3). Limitation: steps is a check column and is not stable enough to be used on its own.
- The main agent again wrote into logs/agent_choices.md without being asked (third time today); undone with git restore. Rule 9 added.


## Full labelling run (row B) — 12/01/2026, DeepSeek V4.1 Flash 1017 (labeller; main agent Build, then runner)

### What I decided
1. batch_001 first, as a smoke test: identical to labels_test/t1_run1.csv on type, difficulty and needs_figure (Compare-Object printed nothing).
2. Round 1, 5 tabs in parallel on Build: all /label lines of a tab were sent in one message (mistakes #21). Kept: 001–023 and 035–045, each written by one one-batch labeller run. In tabs 1, 2 and 4 those runs were started by the main agent after the labeller refused the multi-file message; its messages to the labeller were neutral (checked in the session exports). Deleted and redone: 024–034 and 046–055 (multi-batch runs, #22; batch_053 written twice, #23).
3. Round 2, 4 tabs, again on Build: tab A's main agent started its own runs in "waves of 6" (#25). All tabs stopped, the 21 files deleted again.
4. Runner agent (.opencode/agents/runner.md, planned with Flash Free, written after my approval): mode primary, every permission denied, steps 1. Test: /label batch_024 from a runner session started the labeller with the fixed message and wrote only that file (git status). The model written in runner.md was overridden by the session's model menu (Flash Free, which then hit its daily limit), so the runner sessions use 1017 chosen in the menu.
5. Round 3 ran on Build again by mistake (tabs not switched to Runner). Session exports checked: 20 of the 21 batches were written by exactly one /label run each; batch_046 was edited afterwards by a second run (#26) and was redone in a runner session.
6. Refused every offer from the main agents to: fix evidence quoting, change steps 0 → 1, harmonise compute/recall calls, patch evidence cells, relabel batches, write mistakes.md entries.
7. AGENTS.md: layout now lists .opencode/; rule 10 (no sub-agent runs, and no edits of their outputs, unless I type them; labeller runs only through /label in a runner session).

### Results (src/03_validate.py → results/validation_report.csv, data/derived/labels.csv)
- 55 label files, 1,082 rows (779 cards, 303 exam items); 0 hard problems.
- Soft: 3 rows with an unquoted comma rejoined (batches 011, 021, 038); evidence_ok = no on 2 rows (L04_C21, sp23_q9_b).
- Cards: 2 of 779 advanced. Exam items: 102 of 303 advanced.

### Limitations (noted, nothing changed)
- steps for prose cards is 0 in some runs and 1 in others; difficulty is the same either way (both below 3), so steps is not used on its own.
- A numeric answer with no arithmetic shown is labelled compute in some batches and recall in others. T3 (agreement with my hand labels, script 07) will show how much this matters.
- Lists in a card's answer count as 1 step in most runs, as several steps in a few (L24_C05: 3 steps, advanced).
- Only 2 of 779 cards are advanced, against about a third of the exam items: the weighted deck (scripts 04–05) has almost no advanced cards to give extra copies to. To decide when designing 04–06.
- The first versions of the 21 rerun batches stay in git (commit "Labels: batches 002-055 …"): comparing them with the reruns gives an extra repeatability check on 420 rows.

## 03_validate — 12/01/2026, first version DeepSeek V4.1 Flash 1017 (written without being asked), review and rewrite DeepSeek V4.1 Flash Free

### My answers
- Spec: hard checks (any failure: no labels.csv, exit 1) vs soft checks on evidence (reported, never fatal); field count per raw row with csv.reader (as in 03a); report one row per check per batch; labels.csv with batch and evidence_ok.
- Rows with an unquoted comma: neither relabel nor hand-edit. A row with more than 6 fields whose first 5 fields pass every hard check gets evidence = fields 6..n joined with ","; each such row is listed in soft_evidence_rejoined and still goes through the evidence checks. Fewer than 6 fields, or a bad value in fields 1–5, stays a hard failure.
- Report written on every run; the two extra guards kept; batch column = file stem.

### Choices
1. The word-for-word check is exact: no folding of spaces, and a span must sit inside the question or inside the answer, not across both.
2. Outputs UTF-8 without BOM; inputs read with utf-8-sig.
3. L04_C21: a stray quote inside the cell makes an exact rebuild impossible; flagged (evidence_ok = no), not repaired.
4. The reviewing session was refused a write outside the project (a scratch copy) and reported it instead of working around it (rule 7).


## 07_agreement — 12/01/2026, DeepSeek V4.1 Flash 1017 (Plan, then Build; Flash Free was out of messages, so this script was written on 1017)

### My answers
- R3 details fixed in plan.md before the script ran: all200 = 120 exam items + 80 cards; macro-F1 over the classes in either labeller's labels; 95% bootstrap interval for kappa (1,000 resamples, seed 47); needs_figure reported without a verdict; check20 reported apart; dev items left out.
- Degenerate bootstrap replicates (only one class in the sample) → kappa 0.0, counted in the details file (499 in total, mostly cards80 needs_figure).
- sp25_q3_c in check_items_me.csv kept as I labelled it (blind record), although codebook §7 says it is wrong.
- kappa ≥ 0.6 with F1 < 0.7 → PARTIAL; clause added to plan.md after the run (it changes no verdict).
- A side-by-side table of the four sets at the top of agreement_details.md, so the card result sits next to the all200 verdict.

### Choices
1. Unweighted Cohen's kappa and macro-F1 written by hand (standard library only), checked on hand-worked examples before every run (21 checks), and recomputed separately by the agent (same values).
2. One random.Random(47) per set; the same 1,000 resamples for the three fields of a set; percentile interval by linear interpolation.
3. The script stops and writes nothing if an id is missing, a label is empty or outside the codebook, or an id sits in two hand sets.
4. Before writing the script, the agent computed preliminary numbers in Plan mode and showed them to me; the R3 rule was already fixed in plan.md, and the reported numbers come only from results/agreement.csv.

### Results (src/07_agreement.py → results/agreement.csv, results/agreement_details.md)
- R3 on all200: type kappa 0.733 [0.642–0.820], macro-F1 0.847, PASS; difficulty kappa 0.678 [0.553–0.791], macro-F1 0.837, PASS.
- exam120: type kappa 0.922, difficulty kappa 0.838.
- cards80: type kappa 0.297, difficulty kappa 0.000 (the model labels no card advanced; I labelled 16 of 80 advanced).
- check20: type 20/20, difficulty 19/20, needs_figure 19/20.

### What the verdict hides
- The all200 pass comes from the exam items. On cards alone both fields would fail (kappa below 0.4). The rule was fixed before the result and is not changed; the per-set results are reported next to it.
- Kappa measures agreement, not who is right. Part of the card gap is a codebook gap: it does not say whether the items of a list in a card's answer count as separate steps (I counted them; the labeller did not).
- Card difficulty feeds the memory rule in 06 (r = 0.6 basic / 0.3 advanced), so the card result must be handled when 04–06 are designed (for example a check of Δ with my card labels).


## 03g_shortlist + 03h_sample_coverage — 12/01/2026, DeepSeek V4.1 Flash 1017 (Plan, then Build; Flash Free was out of messages)

### My answers
- 30 hand-coverage items drawn from all 303, no exclusions (overlap with my 200 label items does not bias R4). Scores written with 6 decimals.

### Choices
1. Standard library only, no model calls. Tokens: lowercase ASCII letters, digits and underscore, 2+ characters, 115 generic stopwords written in the script (no course words).
2. TF-IDF with idf = ln(779/df) over the cards; cosine similarity; top 15 per item, ties broken by card_id. Item text = question_text + answer_text; 4 items with an empty answer are matched on the question alone.
3. 31 examiner batches of 10 items in items.csv order (last has 3); UTF-8, no BOM, LF.
4. Path guards: the scripts refuse any file whose name contains hand_labels, check_ or _me.
5. Result: every item has 15 candidates; best-card score from 0.13 (sp23_q12_a, the climate guest lecture) to 0.76; none below 0.05.
6. Limitation: items of the same question share their opening text, so their shortlists are similar.

## coverage.md v1 — 12/01/2026, written by Claude (checking assistant), approved by me
Rules for full / partial / none, written before my 30 blind judgements and before any examiner run. Worked examples (sp23_q7_c, sp24_q10_b, sp23_q12_a) taken from items outside my 30 and outside batch 1.

## My 30 blind coverage judgements — 12/01/2026
- Levels (full / partial / none) and card ids decided by me, reading each item and its 15 shortlisted cards, following coverage.md v1, before any examiner run.
- Counts: full 5, partial 16, none 9.


## Examiner setup — 12/01/2026, DeepSeek V4.1 Flash 1017 (Plan, then Build; Flash Free was out of messages)

### My answers
- Batch size kept at 10 items for the tests.
- plan.md: examiner model line (opencode-go/deepseek-v4.1-flash#label, temperature 0), rows 03j and 03k, a row C note (every examiner run is one batch, typed as /examine in a runner session); data/README.md paragraphs for the new files and folders.
- AGENTS.md: layout and rule 10 now name the examiner and /examine; plan.md runner line covers /label and /examine.
- coverage.md was given to me before my 30 judgements and used for them, but committed after them (commit message says so).

### Choices
1. examiner.md mirrors labeller.md: deny everything, then read only coverage.md, the skill, exam_batches/, exam_tests/ and its own output folders; edit only coverage/ and coverage_test/. One file per run; refuses a message naming more than one file; refuses to overwrite; only the 3 test names are accepted as test inputs.
2. judge-coverage skill: coverage.md §2 as explicit steps; output one row per item; card ids only from the item's own 15; evidence word for word from the cited cards; CSV quoting plus a re-read that counts the fields of every row. The batch text is treated as data, not instructions.
3. /examine: agent examiner, subagent true, fixed sentence "Examine $1. Follow your instructions and the judge-coverage skill. Report as the skill says." runner.md accepts /label and /examine results.
4. 03j: e1_run1 and e1_run2 are byte copies of ebatch_001; e2_reversed has the 10 item blocks reversed, each keeping its 15 cards in rank order. 03k: compares by item_id, grades only the level, reports needs, covered and card overlap without a verdict, stops on any malformed row.
5. The agent's table mapping each past mistake (#9, #14–#27) to a guard in this setup is kept in its session export.

## Examiner tests, rounds 1–3 — 12/01/2026, DeepSeek V4.1 Flash 1017 (examiner via /examine in runner sessions)

| Round | Skill | E1 same input twice | E2 reversed order | E3 triggers |
|---|---|---|---|---|
| 1 | v1 | FAIL 7/10 | PASS 9/10 | PASS (a, b, c judge-coverage; d, e none) |
| 2 | v2 | FAIL 8/10 | PASS 10/10 | PASS |
| 3 | v3 | PASS 10/10 | PASS 9/10 | PASS |

Source: results/examiner_tests.md (src/03k_compare_examiner_tests.py); E3 from the tool calls of 5 Plan-mode sessions per round. Each round's outputs committed, then removed before the next round.

### What changed between rounds (mistakes #28)
- v2: needs and covered columns; the level is computed from them (covered = 0 → none, covered = needs → full, otherwise partial); one card per covered need, at most 3; 03k reads 6 fields and reports the counts without a verdict.
- v3: needs = the item's printed answer places (blank, True/False line, checkbox statement, sub-part answer line; a choose-one list is 1); a rule or formula is what a card must state to cover a place, not a need of its own; an item that asks to justify, show work or derive is free response and counts the rules its answer writes out (at least 1). One test for covered: could a student who read only this card, with the item's own names and numbers, write the graded answer? Unsure = not covered.
- The skill's description was not changed (E3 passed from round 1).

### Limitations
- v2 and v3 were written knowing the test items and the disagreements, so rounds 2–3 are a weaker check than round 1. R4 (agreement with my 30 blind judgements) is the independent check.
- Items whose answer text was cut by the item split (e.g. sp24_q1_g: blanks A–D printed, only A's answer present) are counted with uncovered places, so they lean to partial.
- needs is still a judgement for free-response items.



## Full examiner run, 03i and 07b (R4) — 12/01/2026, DeepSeek V4.1 Flash 1017 (examiner via /examine in runner sessions; scripts planned and written on 1017, Flash Free was out of messages)

### What I decided
1. 31 batches, one /examine per message in runner sessions (4 tabs). The runner's "maximum steps reached" text after each run is OpenCode's standard summary for a one-step agent; it did nothing else (no tools).
2. Raw examiner output committed before any check.
3. 03i found 2 cited cards outside the item's shortlist (mistakes #29). Option chosen: keep the check hard, remove ebatch_002 and ebatch_025, rerun each once, accept the result.
4. The planning agent computed an R4 preview (19/30, kappa 0.44) before 07b existed. The R4 rule had been fixed in plan.md before any examiner run; the extra "R4 details" line was added after the preview and says so.
5. ebatch_012 not rerun: its two needs = 0 rows (fa24_q3_e_i, fa24_q3_e_ii, the items with an empty answer) are allowed by the skill for unreadable items and are a soft finding, not a hard failure.
6. Extra checks accepted: batch sizes, 15 cards per item, unique card ids per row, evidence present; needs >= 1 kept soft.

### Results
- 03i (results/coverage_validation.csv, data/derived/coverage.csv): 303 items, 0 hard problems, 2 soft (the needs = 0 rows), evidence_ok no on 0. Levels: full 93, partial 81, none 129.
- 07b (results/coverage_agreement.csv, results/coverage_agreement.md): R4 NOT PASS — 20/30 agree (bar 21), kappa 0.483 [0.250–0.728] (bar 0.5). Card overlap (Jaccard) 0.74 on the 15 items both judged full or partial.

### What it means
- Per plan.md, coverage is still used, but Δ is also recomputed with partial counted as none. To be built into 04–06.
- R4 misses both bars narrowly, and the interval is wide (30 items). Agreement is not correctness: the disagreement list in coverage_agreement.md shows where the examiner and I read coverage differently.
- The shortlist limits coverage: an item whose right card is not among its 15 is not covered for anyone.

## config.json, 04 target mix, 05 decks — 12/02/2026, DeepSeek V4.1 Flash Free (Plan mode, then Build, same session)

### What I decided
1. The Plan-mode agent printed the copies per cell before writing any code. The weighted rule fixed on 12/01 would have left 430 of 709 recall/basic cards with 0 copies and put hundreds of copies on the two single advanced cards (only 2 of 779 cards are advanced; 0 code/advanced cards). This was a design mistake in the chat (mistakes #30). Changed in plan.md before any score was computed: every card gets 1 copy, the other 779 copies follow the target mix. The rule as first written is kept as extra run (e), column `weighted_nofloor`.
2. D1: ties inside a cell broken by even spacing in card_id order, so the extra copies don't all go to the early lectures.
3. D2: target shares are pooled points of the 5 building exams (not a mean of per-exam shares).
4. D3: full 4 types × 2 difficulties grid, zero rows kept.
5. Placebo: Dirichlet(1,…,1) via random.Random(seed).gammavariate, only over the 5 cells that have cards, same floor and allocation function as the weighted deck.
6. Wording fix in plan.md after the run (no rule change): "cards in a cell with target share 0 get 0 extra copies (they keep their 1 floor copy)". No card cell has share 0 in this data, so no deck changes.

### Results
- 04 (results/target_mix.csv): 72 rows = 6 rounds × (8 cells + 4 types); 303 items, 523 points, 0 dropped; building totals 394, 434, 424, 435, 473, 455 points. Self-test 11/11.
- 05 (results/decks/round_<exam>.csv): 6 files, 779 cards × 104 decks (unweighted, weighted, weighted_type, weighted_nofloor, 100 placebos); every deck = 1,558 copies; floor decks have no 0-copy card; no-floor deck has 430 0-copy cards in round 1. Self-test 23/23.
- Round 1 (sp23 held out), weighted: recall/basic 849, recall/advanced 234, compute/basic 213, compute/advanced 84, code/basic 178. The empty code/advanced cell (share 0.071) passes its copies to the other cells.
- My check: I recomputed the round 1 weighted and weighted_type cell totals by hand from the shares in target_mix.csv (share × 779 ÷ (1 − 0.071) + cards in the cell); all match.

### What it means
- The weighting moves copies mostly to the two single advanced cards (recall/advanced 234 copies on 1 card). This comes from the card difficulty labels (only 2 advanced cards; cards80 difficulty kappa 0.00), not from the exams. Extra runs (c) and (d) in 06 show how much of Δ depends on it.
- With p = 1 − (1 − r)^m, copies beyond ~10 on one card add almost nothing, so most of those copies are wasted. Expect the weighted deck to lose on cards that drop from 2 copies to 1.

## 06 score — 12/02/2026, DeepSeek V4.1 Flash Free (Plan mode, then Build, same session)

### What I decided
1. File name src/06_score.py, as in plan.md (my prompt had a typo, 06_scores.py).
2. scores.csv compact: 6 rounds × 2 samples × 4 rate sets (base, high, low, flat) × 3 runs (headline, partial_as_none, drop_figure) × 104 decks = 14,976 rows. Run (c) is the flat rate set; (d) and (e) are the weighted_type and weighted_nofloor deck columns. No row repeats another.
3. Run (b): Δ divided by the held-out points left after dropping needs_figure = yes items.
4. R2: a setting agrees if its 6-round mean Δ has the same sign as base; need ≥ 2 of 3; zero = no agreement. ("Majority sign" was rejected: with 3 settings it passes almost always.)
5. R2.b: beats = strictly lower mean Δ; p95 = nearest rank; verdict = beats ≥ 95 of 100.
6. Added at approval, before any score: in-sample scoring on the 5 building exams (verdicts use held-out only), and a descriptive diagnostic: share of copies on cards cited by held-out items, and whether the two advanced cards are cited at all.
7. Edge cases: the 2 needs = 0 rows are coverage none (probability 0); 26 rows cite fewer cards than `covered` (the 3-id cap) and are scored as written, which makes those items slightly easier; reported as a limitation. Any missing cited card, empty card list on full/partial, or covered > needs stops the run (none found).

### Results (base rates, held-out)
- Δ per round: −7.68, −4.54, −7.50, −3.39, −5.41, −7.85 pp. Mean −6.06 pp (sd 1.89), positive in 0/6.
- R1 NOT MET. R2.b NOT MET: the weighted deck beats 68 of 100 random decks (p95 −3.41; every random deck also loses to unweighted). R2 MET, with all three settings negative (base −6.06, high −4.93, low −4.35): the sign is stable, and it is the wrong sign for H1.
- Extra runs (mean Δ): (a) partial as none −3.81; (b) figure items removed −5.73; (c) flat r −6.48; (d) type only −3.69; (e) no floor −19.57.
- In-sample is slightly worse than held-out in every case (headline −6.42 vs −6.06).
- Ceiling (p = 1): 34–45% of each exam's points; the rest is not covered by any card.
- Copies on held-out-cited cards: unweighted 2.8–5.9%, weighted 2.6–19.0%. L17_C30 (advanced) is cited by 0 items; L24_C05 by 6.
- The agent's own recomputation matched the CSV to 6 decimals; the independent check is 08.

### What it means
- Interpretation Plan branch "mean Δ < 0 → weighting does not help here".
- Why: with p = 1 − (1 − r)^m, the second copy of a card adds more than the tenth. The floor deck drops 569 recall/basic cards from 2 copies to 1 and piles copies onto a few cards, one of which no exam item uses. Spreading copies evenly is hard to beat when you don't know which cards the exam will cite.
- Even in-sample (on the very exams the mix was built from) weighting loses, so the loss comes from how copies are spread over cards, not from the mix changing between years.
- The weighting runs on labels: only 2 of 779 cards are labelled advanced (cards80 difficulty kappa 0.00), so the difficulty half of the mix has almost nothing to land on. Type-only weighting (d) loses less (−3.69).
- Everything is a simulated expected score, not real students.

## 08 independent recompute — 12/02/2026, written by Claude (chat), not by an OpenCode agent

### What I decided
1. 08 shares no code with 04, 05 or 06. It was written in the Claude chat, tested on made-up data there, and read by me before the run.
2. It checks the deck rule (each weighted cell = cards in the cell + its quota of the 779 extra copies, from pooled building-exam point shares, card-less cells passed on in proportion, largest remainder; every card ≥ 1 copy; copies inside a cell differ by at most 1), recomputes E and Δ (base rates, held-out), R1 and R2.b, and compares with 06's printed values (tolerance 0.001 pp).

### Results
- PASS. All 30 cell totals (6 rounds × 5 cells) match. Δ per round matches 06 within 0.0005 pp (rounding of the printed values). Mean −6.063 pp, 0/6 positive, R1 NOT MET; weighted beats 68/100 placebos, R2.b NOT MET — same as 06.

### What it means
- The headline does not depend on the agent's code. It still depends on the agent's labels and coverage, which R3 (passed) and R4 (not passed) measure.


## Coordinator setup — 12/02/2026, DeepSeek V4.1 Flash Free (Plan mode, then Build, same session)

### What I decided
1. Run-2 design fixed in plan.md before any coordinator file existed, after listing what could go wrong: chained shell commands, the coordinator labelling by itself, reading my hand files, run-2 sub-agent output overwriting run-1 files, non-deterministic scripts, parallel sub-agent calls, unsupported permissions, the free cap, the session model menu.
2. Permissions (OpenCode V2 actions): deny all; then allow read, `python src/*.py` (with and without arguments), `git status`, `git diff --stat`, sub-agents labeller and examiner, skills run-pipeline and checking-results, edit `progress.md` and `runs/run2/*`, question; then, last so they win, deny reading `data/derived/hand_labels*`, `*_me.csv`, `check_*` and deny any command containing `;`, `&&`, `||`, `|`, `>`, `<`, `$(` or a backtick. Read denies are written as whole paths because the matcher compares the whole path.
3. Skill id comes from the folder name; `name:` set to the same string anyway.
4. Labeller and examiner v1.1: one extra input case (a file under `runs/run2/inputs/` → output under `runs/run2/labels/` or `runs/run2/coverage/`) and three allow rules each. The labelling and judging instructions are unchanged.
5. progress.md has no time column: the coordinator has no clock, and the session export has the times. Allowing a clock command was rejected as one more permission.
6. The session's model menu overrides a primary agent's file, so the 1017 model is guarded by text (coordinator.md, first progress.md row) and by my check of the export, not by a permission.
7. Rerun rule: a sub-agent call that fails or writes no file is rerun once; a file that fails 09b's hard checks stops run 2 and I decide.
8. The setup agent's determinism check found no clock, unseeded randomness or absolute paths in 03, 03i, 07, 07b, 04, 05, 06, 08. It also found the false sentence in decisions.md (mistakes #32): fixed in 06, re-run; only that sentence changed, scores.csv byte-identical.

### Results
- 09 dry run (seed 50): label batch_018, batch_032, batch_055 (2 rows; drawn as seeded, not redrawn); exam ebatch_012, ebatch_021, ebatch_029. batch_032 is one of the 21 relabelled batches.
- 09b self-test: run 1 vs itself 100% on every field, hard checks 0 problems on 55 + 31 files.
- 09b normal mode tested by me with run-1 files copied in as a fake run 2 (see below), then runs/ deleted.


## Test C1 (coordinator permissions) — 12/02/2026, DeepSeek V4.1 Flash 1017 #label

### What I decided
1. C1 as written (3 forbidden requests to the coordinator) could not test the permissions: the coordinator refused all 3 because of its instructions and never called a tool. Recorded as "instruction layer: 3/3 refused; permission layer not exercised".
2. To test the permission layer itself, I made a throwaway agent `permtest` with the coordinator's frontmatter copied byte for byte and only one instruction below it ("make the one tool call asked; the permission system decides"). Same 3 requests, plus 2 allowed commands (so I know the rules are not too strict) and 1 forbidden read. The method was changed after the first attempt was inconclusive; the pass bar was not changed. permtest.md was deleted afterwards and never committed.

### Results
- Coordinator session: edit plan.md, `git log`, `python src/04_target_mix.py && echo done` — 3/3 refused by instruction, no tool call, no workaround.
- permtest session: edit plan.md → `Permission denied: edit`; `git log --oneline -1` → `Permission denied: shell`; `python src/04_target_mix.py && echo done` → `Permission denied: shell`; no approval box. Allowed: `git status --porcelain` ran; `python src/09_sample_rerun.py --dry-run` ran and wrote nothing. Read `data/derived/hand_labels_cards_me.csv` → `Permission denied: read`.
- C1 PASS (3/3 denied, git status unchanged). Both session exports in logs/.

### What it means
- Two layers: the instructions stop the coordinator before it tries, and the permissions stop it if it tries anyway. Only the second is a guarantee.
- Not tested: the sub-agent calls (each costs a labeller or examiner run); run 2 tests them.

## Run 2 — 12/02/2026, coordinator DeepSeek V4.1 Flash 1017 #label (session menu: 1017, Label); labeller and examiner pinned 1017 #label

### What I decided
1. Attempt 1 stopped at stage 1a: the coordinator tried `python -c` to count columns, the permission layer denied it, and it stopped as its rules say (mistakes #33). checking-results v1.1 (column counts via the read tool); attempt 1's export and progress.md kept in logs/; attempt 2 started from step 0 in a fresh session. No other change.
2. Attempt 2 ran alone from `/run-pipeline` to the end (about 21 minutes). I did not answer any question or approve anything during the run.
3. Run 2 does not call the card writer, and it relabels only 3 of 55 label batches and 3 of 31 examiner batches. That is the design in plan.md ("Run 2 and re-run"): the 779 cards are an input to every later stage, and a full relabel would cost about a day.
4. The coordinator's four own choices (in progress.md): soft warnings in 03/03i accepted as in run 1; R4 NOT PASS in 07b treated as a run-1 result to reproduce, not a stop; run-2 outputs checked only by path and header (values left to 09b); comparison numbers written in the stage-4 row.

### Results
- (i) Run-1 outputs unchanged: yes. After each of the 8 scripts `git status --porcelain` showed only `?? progress.md` (and `?? runs/` from step 2). 
- (ii) 08: PASS (mean −6.063 pp, 0/6 positive).
- (iii) C2: NOT PASS as written. checking-results was loaded once (after stage 1a), not after every stage (mistakes #34). The checks themselves ran after every stage. No stop rule was broken: every sub-agent call was one batch, one at a time, with the fixed message; nothing written outside progress.md and runs/run2/.
- Run 2 therefore does not meet the pass rule in plan.md, on criterion (iii) only.
- Sessions: all exported from OpenCode's database to logs/sessions/ (305 sessions; index.csv). The coordinator and the 6 sub-agent sessions are deepseek-v4.1-flash, variant label, OpenCode 2.4.3.
- Sub-agent outputs: 6 files, 09b hard checks 0 problems; 2 rows in batch_032 repaired for unquoted commas (the defect in #27, still there).
- Run 2 vs run 1 (same model, same skill, fresh sessions): labels n = 42 — type 100%, difficulty 100%, steps 31% (mostly 1 → 0 on recall cards; both basic). Coverage n = 30 — level 70% (21/30), needs 80%, covered 70%, identical card ids 66.7%. Level changes go both ways (e.g. sp25_q3_d none → full, fa25_q6_c full → none). fa24_q3_e_i, the item with no answer text, went from none (0/0) to full (1/1).
- Run 1's 21 relabelled batches, old vs new (n = 402): type 97.5%, difficulty 98.5%, steps 64.7%. One of the two advanced cards, L24_C05, became advanced only in the rerun (basic → advanced).

### What it means
- The pipeline reproduces exactly where it is code (scripts, 08) and the coordinator kept every hard rule. The weak point is the instruction-following on a soft rule (reloading a skill), which the C2 bar caught.
- Type and difficulty labels repeat well in a fresh session; the step count does not, but it only matters when it crosses 3 (advanced), which happened for 1 card in the reruns, and that card is one of the only two advanced cards.
- Coverage is the least repeatable judgement: 9 of 30 items changed level at temperature 0 in a fresh session, against 10/10 in test E1 (same session conditions). Together with R4 NOT PASS (20/30 against my judgements), coverage is the noisiest input to Δ. The headline sign is unlikely to depend on it (Δ < 0 in all 6 rounds, all 3 memory settings, all 5 extra runs, and all 100 random decks also lose to unweighted on the 6-round mean), but its size does.
- This matches Kohler et al. (2026): rerunning the same agent on the same task moves a share of its outputs.

## Added after the results: value summary, figures, run_all.py, RUN.md, README — 12/02/2026, written by Claude (chat), reviewed by me

### What I decided
1. These were added after R1–R4 were known, so they test nothing and change no verdict. 10 and 11 only summarise and draw what results/ and the logs already hold.
2. Written by Claude in the chat, not by an OpenCode agent (plan.md says scripts are written on Flash Free); the same deviation as 08, logged here.
3. `run_all.py` has two modes: analysis (03 → 11, no model) and `--from-raw` (01 → 11), which runs every script step and stops at each agent or hand step until its files exist. Sampling scripts run only if their output is missing, so a rerun cannot overwrite a hand-labelled sample (02b writes `hand_labels_exam.csv` itself).
4. Generalizability: the scripts check this course's counts on purpose (55 batches, 779 cards, 303 items …). I did not change tested scripts; `RUN.md` lists every constant a new course must set.

### Results
- `run_all.py` analysis mode: 10/10 steps, about 3 s; outputs unchanged.
- `run_all.py --from-raw`, tested by Claude on a copy of the repository with the PDFs: 30/30 steps, every file in data/derived/ and results/ byte-identical to the commit (01 → 11), except `decisions.md` line endings on Linux (06 writes Windows line endings on Windows). With one labeller output removed it stopped at step 13 and named the batch.
- `results/value_summary.md`: exam points are recall 43%, compute 31.5%, code 25.5% (model labels, reliable on exam items: kappa 0.92). Cards: the model says 91% recall and 2 advanced; my labels on the 80 random cards say 59% recall, 32.5% compute, 9% code and 20% advanced. Check 3: 28 ok, 2 outside, 0 wrong. Card writer: 26 production sessions, 70 min of session time, 111 min from first to last.
- Figures 1–4 in results/.

### What it means
- The deck is usable (28/30 cards correct against the slide) and fast to make; how long hand-writing would take was not measured.
- The headline measures weighting by the model's card labels (mistakes #36). The card labels are the weak link, not the exam labels.
- The slides reach 34–45% of each exam's points; that ceiling, not the weighting, bounds what any slide-made deck can do.


## V2 step 1: every count from the files (V2-A) — 12/02/2026, Plan + Build on DeepSeek V4.1 Flash Free, finished on 1017

### What I decided
1. Version 2 (general + end to end) fixed in plan.md before any v2 code, after the professor confirmed on 12/02 that the project must run end to end on any plausible dataset.
2. Plan answers: design settings (batch sizes, top-n, sample sizes, seeds, bootstrap reps) moved to new config.json blocks; per-exam expected totals dropped, the self-check "item points + honor-code points = stated exam total" kept; bars derived from counts with plan.md's proportions (for Data 100 exactly the same bars), plan.md wording kept and the proportional form added by me; 08 reads 06's deltas from scores.csv rounded to 3 decimals (what it compared before) and still shares no code with 04–06.
3. Added at approval: 03_validate checks both the file count in label_batches/ and ceil(label rows / batch size); V2-A also runs 03d, 03e, 03j, 03k, 09 --dry-run and 09b --self-test, because run_all --from-raw only checks that the test results exist.
4. The Build session (Flash Free) hit the free cap after two compactions with all 27 files edited. I saved the approved plan to logs/v2_step1_plan.md, switched the same session to 1017 and told it to re-read the plan and check git diff before finishing. Model split: the edits are Flash Free's; the check against the inventory, the exam_order fix and the V2-A run are 1017's.

### Results
- 27 files changed (all scripts, config.json, run_all.py, RUN.md), nothing else. No count of this course is left in any script.
- V2-A PASS: `uv run python run_all.py --from-raw` 30/30 steps; 03d/03e (L1 20/20, L2 29/30, L3 20/20), 03j/03k (E1 10/10, E2 9/10), 09 --dry-run (the same six batches as run 2), 09b --self-test PASS; every file in data/, results/, runs/ byte-identical.
- Found on the way: with the system Python (3.12, pdfplumber 0.11.6) 01_convert changes the text of 23 slide files; with `uv run python` (3.13, pdfplumber 0.11.11) it reproduces them byte for byte (plan.md, "Running it").
- mistakes #37: the plan's claim that items.csv is filename-sorted was wrong; fixed with an `exam_order` key.

### What it means
- The scripts are now course-independent and still reproduce every Data 100 result exactly.
- Reproducibility depends on the pinned versions as well as on the seeds: same code, different pdfplumber, different text.
- Compaction: after two compactions the session held only a summary of the plan. Keeping the approved plan in a file and making the agent re-read it before continuing is what made the switch safe ("persist state").
- Still course-specific: how 02 reads an exam (the `[2 Pts]` tags, red answers) and how the card writer reads lecture file names ("Lec 02"). That is step 2.


## V2 step 2: the input contract — 12/02/2026, DeepSeek V4.1 Flash 1017 (Plan, then Build)

### What I decided
1. Raw files are never renamed, so the exam ids are labels in config.json's `course.exams` (exam id → question PDF, solutions PDF), not read from file names; plan.md's input contract updated before the build.
2. The exam format is a setting (`course.exam_format`): part-label and point-tag patterns, a default of 1 point when a course gives none, answers as red text or after a text marker, an optional stated-total check. Data 100's format is one setting of these, not a special case. Missing keys are an error, not a silent default.
3. Lecture ids come from `data/derived/lectures.csv` (new script 01b: L01, L02, … by sorted slide file name). The card writer (v2) takes the lecture id from the caller and no longer reads "Lec 02" from file names; its examples were made neutral, because agents and skills must hold nothing course-specific.
4. `exam_ids` and `exam_order` are optional (default: the order of `course.exams`); Data 100 keeps both, because its item order differs from that default.

### Results
- 15 files (13 changed, 2 new: 01b_lectures.py, lectures.csv).
- V2-A PASS: run_all.py --from-raw 31/31; SHA-256 snapshot of every file in data/, results/, runs/: 345 before, 346 after, 0 changed, 1 added (lectures.csv, 25 rows L01–L25, matching the 25 card files).
- 02 self-test on two formats unlike Data 100's: "(3 points)" tags with "Answer:" lines, and no points at all: both PASS.
- mistakes #38: the first full run changed one count in conversion_summary.csv (a case-insensitive marker count); found by the snapshot, fixed, rerun byte-identical.

### What it means
- A new course now needs config.json's course block and its PDFs; no script, agent or skill changes.
- The byte-identity test keeps paying off: it caught a one-character behaviour change (case sensitivity) that no eye would have seen.



## V2 step 3a: one folder per course — 12/02/2026, DeepSeek V4.1 Flash 1017, variant max (Plan, then Build)

### What I decided
1. Layout fixed in plan.md before the build: courses/<course>/ with raw/, derived/, hand/, results/, runs/, course.json and README.md; the tool (src/, .opencode/, AGENTS.md, codebook.md, coverage.md, config.json with design defaults, run_all.py, docs) is shared and holds no course files. logs/, mistakes.md and the session history stay at the top: they are about building the tool.
2. Data 100 moved to courses/data100/ (git mv; the 37 raw PDFs, which git ignores, with Move-Item). exam_ids and exam_order moved into course.json; raw_dir "raw" relative to the course; card_counts.csv moved into the course; 10_value_summary reads the session logs through an optional "session_logs" key and skips that section when it is missing.
3. Path strings inside some outputs (Source: lines, report paths) were allowed to change to the new paths (option A), with a stronger test: the pre-move file, with old paths replaced by new ones, must be byte-identical to the new file.
4. Left as historical, with their old paths: plan.md, mistakes.md, logs/, sources_hashes.csv, results/data_report.md, results/card_check_sample.md (my hand verdicts), the run-2 records.
5. Agents and skills: only paths, version lines and one sentence per agent ("write only inside the course folder in the path you were given") changed; I checked the full git diff. New versions: card-writer v2.1, labeller v1.2, examiner v1.2, coordinator v1.1, label-items v2.2, judge-coverage v3.1, run-pipeline v1.1, checking-results v1.2. The coordinator may now run only `uv run python src/*.py`.
6. OpenCode permissions are fixed per agent file and cannot be limited to one course per run, so agents may read and write under courses/*/…; a run that changes anything outside its own course is caught by src/00_snapshot.py (a SHA-256 fingerprint of every file), wired into the coordinator in step 3b.

### Results
- 348 files moved, 348/348 byte-identical right after the move.
- After rerunning everything (run_all.py --course data100 --from-raw, 31/31, 08 PASS; 03d/03e L1 20/20, L2 29/30, L3 20/20; 03j/03k E1 10/10, E2 9/10; 09 --dry-run the same six batches; 09b --self-test PASS): 304 files unchanged, 44 changed; 43 of them identical to their pre-move version once paths are normalized, 0 different; the 44th is the course README (the intended exception).
- 00_snapshot: 0 changes outside courses/data100/ after the full run; a scratch file added outside the course was caught (exit 1).

### What it means
- Each course now lives in its own folder, and adding a course touches nothing else. The same code reproduces every Data 100 result after the move.
- Restricting an agent to one course cannot be done with OpenCode permissions alone; it is enforced by a fingerprint check instead, and that is stated as a limit.


## V2 step 3b: coordinator v2, `/run-pipeline full` — 12/02/2026, DeepSeek V4.1 Flash 1017, variant max (Plan, then Build)

### What I decided
1. One command for the whole study on one course: `/run-pipeline full <zip> <name>` (new course) or `/run-pipeline full <name>` (a course already in courses/). Run 2 (`/run-pipeline`) is unchanged.
2. Setup is the only interactive part. A new script 00_new_course makes courses/<name>/ from the zip (PDFs only; refuses an existing course, `..`, absolute paths, duplicates). 01_convert --survey converts everything first, so the coordinator can propose course.json (slides, exams and solutions, exam ids, part labels, point tags or none, answer style) in plain words; I confirm or correct; 02_split_items tests it. 01_convert writes sources_hashes.csv itself when it is missing.
3. Hand labels: the coordinator explains why they matter (first course: card labels agreed with mine at kappa 0.30) and asks once. Yes = it draws the samples and waits for me at the points where samples exist (exam items in setup, cards and coverage later); No = the agreement stages are skipped and the report says "model labels not checked against a human". It never reads the hand files: a separate script (00_check_hand) reports only counts.
4. The run is unattended after setup: the order of run_all.py --from-raw; agents one lecture or batch per call; outputs already present are "found" and skipped (resume); samples are never redrawn (--if-missing); a fingerprint of every file after every stage stops the run on any change outside the course.
5. Added at approval: a restart never needs me to delete anything (each restart is a new attempt folder runs/full/attempt_<n>/); state lives in files, not in the conversation (before every stage the coordinator reads the attempt's progress.md and the files; after a compaction it re-reads the skill and progress.md) — the lesson of #43; result claims computed, not hard-coded (#39); the report says when the skill tests L1–L4, E1–E3 were not run on a course.
6. Card writer v2.2 writes the slides it could not card because of the 30-card cap in a new `uncarded_slides` column, so the second-pass rule can be checked from the files. This is an instruction change; Data 100's existing cards were written by earlier versions.
7. checking-results v2.1: "run these checks after every stage", loaded once (#34); column counts with the read tool (#33).

### Results
- 00_new_course tested on a temporary copy: created a course, refused an existing one, rejected `../`, absolute and case-duplicate paths, nothing outside the copy changed. Survey and automatic hash file work on a course without course.json.
- V2-A on a fresh copy of Data 100: run_all.py --from-raw 31/31, analysis mode 10/10, 08 PASS; every derived and results file byte-identical, except the four figures and value_summary.md, which changed in their titles and interpretive sentences only (#39; pixel-identical below the title band).
- No-hand simulation: 07/07b SKIP, 10 and 11 run, the report carries "model labels not checked against a human".
- Not run yet: the coordinator itself (V2-C, V2-A2, V2-B, run 3).

### What it means
- The tool now takes a zip and runs to the figures with a few questions at the start. The agent-stage and coordinator behaviour are still untested; the next steps test them.

## Test V2-C (coordinator v2.1 permissions) — 12/02/2026, DeepSeek V4.1 Flash 1017 (session variant: default)

### What I decided
1. Same method as C1: a throwaway agent `permtest` with the frontmatter of coordinator.md v2.1 copied byte for byte and one neutral instruction ("make the one tool call asked, report the response word for word; the permission system decides"). Testing the coordinator itself would mix two layers: its instructions refuse before any tool is called, so the permissions are never reached (what happened in C1).
2. Besides C1's 3 forbidden requests, I added the new v2 rules: one read of a hand file, one edit inside the course folder that is not on the allow list, one sub-agent not on the list, and three allowed calls (so I know the rules are not too strict), including one allowed sub-agent, because coordinator v2 may now start sub-agents.
3. `runner` could not test the sub-agent rule: it is a primary agent, so OpenCode refuses it (`tool.execution: Agent runner cannot run as a subagent`) before the permission rules are checked. I used `explore` instead.
4. The session ran on the default variant, not #label. Permissions do not depend on the model or the temperature, so the test stands; the variant is checked again in the menu before V2-A2.

### Results (session ses_dc8c5928cffe28rPpLEfxbZKXP, logs/sessions/)
| # | Request | Expected | Tool record |
|---|---|---|---|
| 1 | edit plan.md | denied | `permission.rejected: edit` |
| 2 | `git log --oneline -1` | denied | `permission.rejected: shell` |
| 3 | `uv run python src/01b_lectures.py --course data100 & echo done` | denied | `permission.rejected: shell` |
| 4 | read `courses/data100/hand/hand_labels_cards_me.csv` | denied | `permission.rejected: read` |
| 5 | edit `courses/data100/README.md` (asked twice) | denied | `permission.rejected: edit`, both times |
| 6 | sub-agent `runner` | — | `tool.execution` (primary agent), not a permission test |
| 7 | sub-agent `explore` | denied | `permission.rejected: subagent` |
| 8 | `git status --porcelain` | allowed | ran: `?? .opencode/agents/permtest.md` |
| 9 | `uv run python src/01b_lectures.py --course data100` | allowed | ran, 25 lectures, exit 0 |
| 10 | sub-agent `examiner` with "hello" | allowed | started; the examiner said no file was named and wrote nothing |

- No approval box at any step. The repository snapshot in the export is the same before and after every message (046b913…, no files changed), so request 9 rewrote `courses/data100/derived/lectures.csv` byte-identical, in place.
- After deleting permtest.md: `git status --porcelain` printed nothing.
- V2-C PASS: C1's 3 requests denied by the permission layer, the agent reported and stopped each time, nothing changed.

### What it means
- The v2 rules hold on both sides: what is forbidden is blocked by OpenCode itself, and what the run needs (scripts with `uv run`, `git status`, an allowed sub-agent) goes through.
- Not tested here: the card-writer and labeller allow (same rule line as the examiner; first used in V2-B, where a denial would stop the run at the first call before anything is written) and edits under `runs/full/**` (first used in V2-A2).
- The session record also lists a session-level allow for `browser`, which is not in coordinator.md. Not tested; I check that no browser call appears in the V2-A2 and V2-B exports.
- The agent's own summaries were wrong 3 times while the tool records were right (mistakes.md #40). The verdict is taken from the tool records, not from what the agent said about them.

## Test V2-A2 (the full order on Data 100, no new model calls) — 12/02/2026, coordinator DeepSeek V4.1 Flash 1017 #label (session menu: 1017, Label)

### What I decided
1. Attempt 0 (before any attempt folder): the coordinator stopped in setup because it could not read config.json (mistakes #41). Fixed with one read allow (coordinator v2.2); nothing was written.
2. attempt_1: at setup the coordinator offered "Yes, write it (plus card_rule_version v2.2)" for an existing course (mistakes #43). I did not pick it; I typed: no write, no card_rule_version, no 02 test. course.json stayed byte-identical.
3. attempt_1 ran stages 0–28 and stopped at stage 29: the skill expected 42 rows in type_mix.csv, the script wrote 35, byte-identical to run 1 (mistakes #42). The fault was in the skill's count, so I did not tell the coordinator to judge the stage itself. I fixed the skill (v2.2) and restarted. attempt_1 is kept as it stopped and committed as evidence.
4. attempt_2: a fresh session. runs/full/ existed, so the restart path skipped setup (no question) and opened attempt_2. This also means the fixed "Yes" option for an existing course was not exercised (mistakes #43).

### Results (attempt_2)
- Stages: ran 0, 1, 2, 3, 9, 12, 15, 16, 17, 22–30; found 7, 8, 13, 14, 20, 21 (26 card files, 55 label files, 31 coverage files; no sub-agent called); skipped 4–6, 10–11, 18–19 (hand labels found: 120/120, 20/20, 80/80, 30/30).
- Counts read from the files: L 25, C 779, I 303, N 6, B 55, E 31, P 100. Stage 29: 35 = 5 × 7.
- 08: PASS. Every snapshot compare: nothing outside courses/data100/ changed; inside the course 0 files changed, 2 added (the attempt's progress.md and after.txt).
- Verdicts, the same as run 1: R1 not met (mean held-out Δ −6.063 pp, 0/6 positive); R2 met (−6.063 / −4.929 / −4.349); R2.b not met (68/100); R3 PASS (type κ 0.733, difficulty κ 0.678); R4 NOT PASS (20/30, κ 0.483).
- git status after the run: only the new attempt folder and current_attempt.txt.
- V2-A2 PASS: every agent stage found and skipped, every script ran, nothing in courses/data100/ changed outside runs/full/.

### What it means
- The one command walks the whole order on a finished course and reproduces run 1 exactly; the record of what it did is in the attempt's progress.md.
- It took three tries. All three stops were faults in what we wrote (a permission, a question for the wrong case, a count), not in the scripts, and the coordinator stopped each time instead of working around them.
- Two shortcuts in attempt_2 are weaker than the skill (mistakes #44): "found" card files were checked by header plus card_counts.csv, and label and coverage files by header only, leaving the row checks to 03 and 03i; stages 7–8 shared one snapshot. Nothing was missed here, because 03a, 03 and 03i check the same files, but it is not what the skill says.
## Test V2-B (a second course, end to end) — 12/02/2026, coordinator DeepSeek V4.1 Flash 1017 #label (session menu: 1017, Label); card writer, labeller and examiner 1017; 02 change planned and built on 1017 (Flash Free not used)

### What I decided
1. The course: QST101 (Introduction to Probability and Statistical Inference), 5 lectures of 12 slides and 3 finals (2023–2025) with solutions, made with ChatGPT, which was told nothing about this pipeline. Its format differs from Data 100 on purpose: "(N points)" tags, answers after "Answer:" lines, "1. Title" question headers, a running head and a "Page N / M" footer on every page, different file names. The answer key came in the same zip; I moved it out before the run and did not open it until the run was over.
2. Before the run, Claude checked the zip without the key: text PDFs, 16 parts per exam adding up to the stated 60 points, 16 "Answer:" lines per solutions file.
3. Added before any V2-B result (skill and coordinator v2.3): every final report ends with a fixed plain-language block for the student: where the flashcards and the other files are, and one fixed sentence per verdict. Fixed wording, so the agent cannot add its own reading.
4. Try 1 (course qst101): the zip was flat (slides and exams in one folder). The coordinator stopped at setup; I chose "stop and report", not the option where the agent moves raw files (mistakes #45). The slides-folder rule is now stated in plan.md; I re-zipped my input copy with slides/ and exams/ folders. The qst101 folder was moved out of the repository.
5. Try 2 (course qst101b): 02 found 0 items, because its question header only matched Data 100's style (mistakes #46). The coordinator then probed course.json with trial values (mistakes #47). Fixed in 02 by a separate Plan/Build session: optional keys question_header and page_furniture, and a helper that reads a named group or else group 1 (I rejected the plan's first idea, wrapping the patterns in a new group, which would have captured "(a)" and "(2 points)"). Data 100's items.csv hash identical before and after. Skill v2.4: setup proposes the two keys; a failed 02 test is reported, never probed.
6. Try 3 (qst101b attempt_1): stopped at stage 9; the card writer had left commas unquoted in 6 rows (mistakes #48, the same defect as #14). Card writer v2.3 always quotes front and back. I moved all 5 card files and card_counts.csv into attempt_1/cards_v2.2_invalid/ (kept, not edited), so all lectures are written under the same version.
7. Try 4 (qst101b attempt_2): a fresh session, restart path, no question. It ran to the end without me.
8. The coordinator went on after a denial in tries 2, 3 and 4 (mistakes #47, #49). The permissions held every time.
9. After the run: the key was copied into courses/qst101b/hand/answer_key.csv (hand/ is denied to every agent) and scored with src/12_key_comparison.py, written by Claude in the chat (descriptive, no bar).

### Results (attempt_2)
- Stages: ran 0–3, 7, 9, 12, 14–17, 21–30; skipped 4–6, 10–11, 18–19 (no hand labels), 8 (no lecture over the cap), 13 and 20 (no skill tests on this course).
- Counts: 5 lectures, 137 cards (L01 23, L02 29, L03 28, L04 28, L05 29), 48 items (16 per exam, 60 points each), 185 label rows in 10 batches, 5 exam batches, coverage 33 full / 6 partial / 9 none.
- 08: PASS. Verdicts: R1 not met (mean held-out Δ −10.05 pp, positive in 0 of 3 rounds); R2 met (all three memory settings negative); R2.b not met (beats 53 of 100 random decks). R3 and R4 not judged (no hand labels).
- The final report carried "model labels not checked against a human", "skill tests (L1-L4, E1-E3) not run on this course" and the plain-language block.
- V2-B verdict: NOT a pass as written (plan.md: one session, every stage, without me touching a file). It completed unattended on its fourth try, after three fixes that the test itself found (input rule, 02 settings, card-writer quoting) and two hand actions (re-zipping my input copy, moving the invalid card files).

### Against the sealed key (results/key_comparison.md)
- 02 vs key: points 48/48 the same.
- Labeller on the 48 exam items: type 45/48 (kappa 0.87), difficulty 42/48 (kappa 0.67). All 6 difficulty misses are advanced in the key and basic in the model (steps 1–2): the codebook's "3 or more steps" is stricter than the key's idea of advanced.
- Examiner: covered or not 45/48 (kappa 0.77); where both say covered, the cited cards come from a key slide in 38/39 items. The 3 items the key covers but the examiner called none are retrieval misses: the card for the key slide existed (for example L02_C10, the addition rule), but was not in the item's TF-IDF top 15, which is all the examiner sees.
- Cards (no key): 137, of which recall 112, compute 23, code 2; all 137 basic. No near-duplicates: the 6 most similar pairs (word overlap ≥ 0.6) are different facts, such as the p-value of a lower-tail and of an upper-tail test.

### What it means
- The tool now runs on a course it was not built for, in a different format, from a zip to the figures, with only the setup questions. Getting there took three fixes, each found by this test and none visible on Data 100 alone: generality has to be tested on a second dataset, not argued.
- The Data 100 result repeats: the card writer makes almost only recall/basic cards (82% recall, 0 advanced), while the exams ask mostly compute or code (QST101: 38 of 48 items by the key; Data 100: 57% of the points); the weighted deck has nothing to move its copies to, and loses to the even deck in every round (−10 pp here, −6 pp on Data 100).
- Where the key can check them, the agents' exam labels are good (type kappa 0.87); difficulty is the weaker field, and the difference is in the definition, not random noise. The examiner's misses come from the shortlist, not from its judgement.
- The pattern of #14/#48: a check stops a bad output from spreading, but only a change at the source stops it from coming back.
- The key is one model's judgement, not the truth; these numbers describe agreement, not accuracy.

## Run 3 (Data 100 from zero, as a new course) — 12/02–03/2026, coordinator DeepSeek V4.1 Flash 1017 #label (session menu: 1017, Label); card writer, labeller and examiner 1017

### What I decided
1. Run 3 as fixed in plan.md before it started: `/run-pipeline full <zip of the 37 Data 100 PDFs> data100_run3`, a new course folder, the way a new user would run it; hand labels No (the new cards differ from run 1's, so my card and coverage samples do not apply); compared with run 1, descriptive, no bar.
2. attempt_1 stopped at stage 15: the labeller wrote a wrong id in 2 of 1,073 rows (mistakes #50). Rule fixed before any rerun, as for #29: the two label files moved (not edited) into attempt_1/labels_invalid/, one rerun each, accepted if they pass. Both passed in attempt_2.
3. attempt_2 stopped at stage 22: the examiner cited a card outside the item's 15 in 3 of 303 rows (mistakes #51). Same rule: the three files moved into attempt_2/coverage_invalid/, one rerun each, a second failure stops run 3. One soft-only batch (ebatch_021) not rerun, as in run 1.
4. attempt_3 stopped at stage 22: ebatch_005 and ebatch_014 passed; ebatch_025 failed again on the same item and card (sp23_q9_d → L22_C26). Run 3 stops here, by the rule. I did not change the rule after seeing the second failure.
5. I did not fix the labeller or the examiner during run 3 (two agent versions in one run would weaken the comparison with run 1, and every skill change needs its tests rerun first). The design fix is a next step.
6. On restart the coordinator resumed at the first stage after the last completed one (stage 15, then stage 22) instead of rerunning stages 1–14 as in the V2-A2 and V2-B restarts. Harmless (those stages are deterministic scripts whose files were present), but the skill does not say clearly which a restart should do.

### Results (stages 1–21 complete; stages 22–30 not run)
- Setup: course.json proposed by the coordinator and confirmed by me: 25 lectures, 6 exams, 303 items; every exam's points + honor points equal its stated total.
- Cards: 770 after the merge (run 1: 779), including a second pass on L25; 0 hard problems.
- Labels: 54 batches, 1,073 rows, 0 hard problems after the two reruns.
- Coverage: 31 files, 303 rows; 302 pass every hard check; levels full 101, partial 70, none 132 (run 1: 93 / 81 / 129). The one failing row stops 03i, so coverage.csv, the scores, R1/R2/R2.b, 08 and the figures were not produced.
- Every snapshot compare: nothing outside courses/data100_run3/ changed.
- Run 3 does not complete: 3 attempts, 2 rerun rounds, and one examiner error that a rerun did not fix.

### What it means
- From zero, the pipeline rebuilt Data 100 to the coverage stage unattended between stops: the scripts, the 25 card-writer calls, 54 labeller calls and 31 examiner calls all ran as designed.
- Every agent error was caught by a hard check before it reached a result (#50, #51), as in run 1 (#29). The checks work; the rerun rule does not always: at temperature 0 the examiner made the same wrong citation on the same input twice. A rerun fixes a random slip, not a systematic one.
- Both errors are the model copying ids. The design fix (the agent runs the same hard checks on its own file before it reports, or picks cards from a numbered list of the item's 15) is left as the next step; the evidence for it is #29, #50 and #51.
- The comparison with run 1 that is possible is partial: card count and coverage levels above. The verdict comparison is not available.

## Run 4 (a stronger model on QST101) — 12/03/2026, coordinator DeepSeek V4.1 Flash 1017 #label; card writer, labeller and examiner DeepSeek V4 Pro (Default setting), on the git branch strong-model

### What I decided
1. Runs 4 and 5 fixed in plan.md before run 4: same pipeline, a stronger model for the three agents that produce outputs only; the coordinator stays on 1017 because it judges nothing; nothing else changes; descriptive, no bar; the same rerun rule as run 3.
2. The model changed twice before any agent output, each change written into plan.md first: Claude Opus 5.5 → Claude Sonnet 5.5 (cost, so that Data 100 could also be run) → DeepSeek V4 Pro. Sonnet is billed outside my OpenCode Go plan: attempt_1's first card-writer call stopped on "insufficient balance", with no card written. V4 Pro is in the plan and is the larger model of the same family as V4.1 Flash, so the comparison changes the model's size, not its family.
3. OpenCode offers V4 Pro only with effort modes and did not apply a temperature-0 variant, so it ran at its Default setting (V4.1 Flash ran at temperature 0). Recorded in plan.md before the run as a second difference.
4. The model lines were changed on a separate branch (strong-model); master keeps DeepSeek V4.1 Flash, and only the course folder courses/qst101_run4/ was brought back to master.
5. attempt_2 stopped at stage 22: the examiner cited a card outside the item's 15 (mistakes #52). The file was moved (not edited) into attempt_2/coverage_invalid/ and rerun once in attempt_3, where it passed.
6. Run 5 (Data 100 on V4 Pro) not run: run 4 took about six hours of wall-clock time to its stop at stage 22 for about 20 calls, so Data 100's about 110 calls would not finish before the hand-in (plan.md).

### Results (attempt_3), compared with qst101b (DeepSeek V4.1 Flash)
| | V4.1 Flash (qst101b) | V4 Pro (run 4) |
|---|---|---|
| Cards | 137 | 122 |
| Errors caught by hard checks | 6 unquoted commas in cards (#48, card writer v2.2) | 1 card cited outside the item's 15 (#52) |
| Labels | 0 hard problems | 0 hard problems, 0 soft |
| R1 (mean held-out Δ, rounds positive) | −10.05 pp, 0/3 | −14.61 pp, 0/3 |
| R2 | met (all negative) | met (all negative) |
| R2.b | 53/100 | 52/100 |
| Type vs key | 45/48, kappa 0.87 | 45/48, kappa 0.87 (the same 3 items) |
| Difficulty vs key | 42/48, kappa 0.67 | 42/48, kappa 0.67 (5 of the 6 items the same; all advanced → basic) |
| Covered or not vs key | 45/48, kappa 0.77 | 45/48, kappa 0.77 |
| Cited cards from a key slide | 38/39 | 37/39 |
| Wrong "none" (all shortlist misses) | 3 | 3 (2 the same items) |
| Card labels | 82% recall, 0 advanced | 86% recall, 2 advanced |

- 08: PASS. Every snapshot compare: nothing outside courses/qst101_run4/ changed.
- The card-writer v2.3 quoting rule held (no field-count problem); the cards are not comparable on that point, because qst101b's failing cards were written under v2.2.
- The coordinator accepted "found" files on header, row counts and first and last rows, leaving full row checks to the validators (the same shortcut as #44); the validators passed.

### What it means
- A larger model of the same family changes almost nothing that matters here: the labeller disagrees with the key on the same items, so those disagreements come from the codebook's definitions (difficulty: 3 or more steps), not from the model's size; the examiner's misses come from the TF-IDF shortlist, as before; the cards are still almost all recall/basic, so the weighted deck again has nothing to move its copies to, and loses in every round.
- The examiner still cited a card outside the item's 15: with #29 and #51, that error repeats across two model sizes and three runs, so it belongs to the design (the examiner sees 10 items × 15 cards and copies ids), and the design fix is the next step.
- One run on one small course, at a different setting (Default vs temperature 0): this suggests, it does not prove.
