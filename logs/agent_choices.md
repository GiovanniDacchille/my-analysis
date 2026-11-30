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
