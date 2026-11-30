# Mistakes

A log of things that went wrong during this analysis, how each was discovered,
and what was done about it. Newest entries go at the bottom.

| # | Date | Who | What went wrong | Error type | How it was found out | What was changed |
|---|---|---|---|---|---|---|
| 1 | 11/28/2026 | DeepSeek V4.1 Flash Free, 01_convert run | Its verification compared "Solution:" counts in slide files against 0, giving false errors | Wrong method | The agent's own verification step | Check limited to solution files; script rerun, 0 problems |
| 2 | 11/28/2026 | DeepSeek V4.1 Flash Free, data report | Said exams mention "the first 5 rows are shown below" 24–52 times per file; fa24 has 0 such phrases and about 10 table references. It most likely counted the word "below". | Overclaiming | Claude recounted the phrases in fa24_finals_sols.md | Claim marked wrong in data_report.md; table loss described as "about 10 tables per exam" instead |
| 3 | 11/28/2026 | Claude (checking assistant), dataset check | Said fa25 has "61 scored sub-items" and the 6 exams "about 334 items". That counted the question-total headers as items. | Wrong method | The agent's data report matched item points to each exam's stated total; Claude recounted fa25: 61 = 56 items + 5 headers | Use 303 part-level items as the item count |
| 4 | 11/28/2026 | DeepSeek V4.1 Flash Free, 02_split_items run | Treated a standalone equation number `(1)` in fa25 Q3 as a part label. The next `(ii)` then reset to the question level, producing `fa25_q3_ii` instead of `fa25_q3_f_ii`. | Wrong method | The agent's own check: a list of parts per exam showed a top-level part that was not under a letter; the source line showed `(1)` alone on a line | Part labels restricted to letters; standalone `(n)` lines skipped; rerun still gave 303 items and 523 points, and the id became `fa25_q3_f_ii` |
| 5 | 11/28/2026 | DeepSeek V4.1 Flash Free, 02b_sample run | Counted per-exam totals after reducing the hand sample to the 7 output columns, so the `exam` field was gone; the first run crashed with `KeyError: 'exam'` after printing the sample sizes. | Wrong method | The traceback on the first run | Kept the full hand sample for counting; built the 7-column rows only for writing |
| 6 | 11/30/2026 | DeepSeek V4.1 Flash Free, codebook check (20 items) | Labelled 2 items `advanced` against the codebook's counting rule: on `sp23_q3_a` it added the answer count and the line count instead of taking the larger; on `fa24_q5_d_ii` it also counted solution lines that belong to sub-part (i). | Wrong method | Comparison with my blind labels on the 20 check items | Codebook v1: rules "This item only" and "Never add the two counts" |
| 7 | 11/30/2026 | DeepSeek V4.1 Flash Free, codebook check (20 items) | Labelled `fa23_q1_b` needs_figure = no, although the answer is a column name that only appears in the missing table. | Wrong method | Comparison with my blind labels on the 20 check items | Codebook v1: cues for needs_figure = yes |
| 8 | 11/30/2026 | Me (Giovanni), hand labels on the 20 check items | Labelled `sp25_q3_c` needs_figure = no, although the question says "Based on the plot". | Wrong method | Comparison with the model's labels on the same 20 items | Codebook v1: cues for needs_figure = yes; my label is kept as it was (blind record) |
| 9 | 11/30/2026 | DeepSeek V4.1 Flash Free, card-writer sub-agent setup | Its permission rules deny reading data/derived/cards/, so its own rule "refuse to overwrite an existing LNN.csv" cannot be checked: the sub-agent cannot see whether the file already exists. | Wrong method | The sub-agent reported "permission denied" on data/derived/cards/ during the first test run (L02) | Pending: read access to data/derived/cards/* to be added in .opencode/agents/card-writer.md; L02 to be rerun |

Note: entries 4 and 5 were written into this file by the agent itself, without being asked. Error type of #5 changed from "Bug" to "Wrong method" to fit the five error types from the course slides.

<!--
Keep entries honest and specific. "Wrong variable used in the model; found by
cross-checking column names in data/raw; fixed in src/03_analysis.py" is the
right level of detail. Vague entries defeat the purpose.
-->
