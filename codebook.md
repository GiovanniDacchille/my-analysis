# Codebook v0 (draft) — 11/28/2026, drafted by DeepSeek V4.1 Flash Free from data/derived/dev_items.csv (30 items), revised once on my instructions

Labels for Data 100 exam items and flashcards. Two dimensions: `type` (what the student must do) and `difficulty` (how many steps the answer takes). Every definition is written so that someone who does not know the course can apply it from the question and answer text alone.

The same labels apply to a flashcard, where the front is the question and the back is the answer. A flashcard has no printed options, so `type` names the underlying task rather than the answer sheet.

---

## 1. Type — the underlying task

| label | n of 30 | what the student must do |
|---|---|---|
| `recall` | 14 | state or recognise a definition, property or fact |
| `compute` | 10 | work out a number or a formula |
| `code` | 6 | write or read program text |
| `other/unclear` | 0 | reserved |

All three working labels clear the ≥5 floor; `other/unclear` stays despite n=0.

### `recall`

**Definition:** The student answers by producing or recognising a definition, a property, or a fact, and the item shows no arithmetic or algebra being carried out.

**Use when:** the graded answer is a statement of what is true or what something means — including multiple-choice and True/False items whose options can be settled by knowing or recognising a property, including one-sentence free-text answers that define or describe something, and including items whose reasoning is real but whose arithmetic is nowhere shown (see the visible test under `compute`).

**Do not use when:** the question or the answer/solution shows numbers or symbols being combined (→ `compute`), or the answer is program text (→ `code`). Do not use it as a bin for items you find hard.

**Positive:** `fa24_q6_e` — "Evaluate the following statements." / "⃝ True ⃝ False The recall will never decrease." Settled by knowing how precision and recall move when the threshold drops; nothing is calculated.

**Negative:** `fa24_q1_d_ii` — "What is the number of rows from a full outer join on passport_id?" It sounds like a fact to recall, but the question prints 92, 53 and 52 and they have to be combined, so it is `compute`.

### `compute`

**Definition:** The student answers by working out a number or a formula, with the combining of numbers or symbols written out in the question or the answer/solution — whether or not the result is then written into a printed option.

**Use when:** the question or the answer/solution shows numbers or symbols being combined — arithmetic written out, a formula applied, a count, or a numeric result. The calculation has to be visible, not merely implied by the topic.

**Do not use when:** the answer is settled by recalling a property with no calculation (→ `recall`); or the answer is a query, expression or regex (→ `code`).

> **Visible test:** label `compute` only if the question or the answer/solution shows numbers or symbols being combined (arithmetic, a formula, a numeric result). If nothing like that is visible, label `recall`.

**How the test lands on these 30** (it moved two labels to `recall`; three groups sit near the line):

- Numbers are visible in the question but the answer key shows no work: `fa24_q8_a_i` and `fa24_q8_b_ii` (coordinates and centres given, key is just a label). Under the strict test these are `recall`. The distance work behind them is real, but nothing is shown, and a label has to be readable from the text.
- A formula is visible as context but nothing is combined in the answer: `fa24_q3_f`, `fa24_q3_h`, `sp25_q2_c_i`. Labelled `recall`.
- A numeric result with no arithmetic: `fa24_q7_c_iii` ("reconstruction loss is 0"). Labelled `compute` because the test admits "a numeric result".

**Positive:** `sp23_q7_c` — "Compute the variance of B, Var(B)." The solution writes Var(aX + b) = a²Var(X), then 0.25(225 + 300) = 131.25: the symbols and the numbers are on the page.

**Negative:** `sp25_q2_c_i` — "Which of the following options reduces model complexity?" / "⃝ Increasing λ." A numeric parameter appears, but no numbers are combined; it is a property of the penalty, so `recall`.

### `code`

**Definition:** The student answers by writing or reading program text — a pandas/Python expression, a SQL fragment, or a regular expression.

**Use when:** the graded answer is source text that would be checked as written; the blanks are code positions.

**Do not use when:** the answer is a number, formula, or sentence that merely *talks about* data or about a query.

**Positive:** `fa25_q1_d_ii` — "Fill in blank (ii):" → `teams.sport = 'Basketball'`.

**Negative:** `fa24_q1_d_ii` — "What is the number of rows from a full outer join on passport_id?" About joins, but the answer is a count → `compute`.

### `other/unclear`

**Definition:** The item cannot be placed in any label above without guessing — the text is missing or corrupted, or it depends on material that is not in the item.

**Use when:** after reading question and answer you still cannot say what the student is asked to produce.

**Do not use when:** you personally do not know the course material but the demand is clear.

**Positive:** none in these 30 (0 of 30).

**Negative:** `fa25_q1_b_i` — "What is the granularity of basketball? Answer in at most one sentence." Loose-sounding, but the demand is clear: describe what one row represents → `recall`.

### What happened to the old labels

- **`choose` removed** and replaced by the label of the work needed to pick. The 14 former `choose` items split **13 `recall` / 1 `compute`** (`fa25_q6_c` is the only one that became `compute`).
- **`derive` split** into 9 `compute` + 1 `recall` (`fa25_q1_b_i`, the granularity sentence).
- **`explain/interpret` folded into `recall`**, where it now sits with all other conceptual judgement. This is the weakest join in the codebook: **I am not sure** a future batch will not want a separate `interpret` label for plot-reading items such as `sp24_q9_a`.
- **Borderline type calls**, listed so they can be overruled: `fa24_q7_c_iii` (output is a number, 0, reached by a one-line argument rather than arithmetic); `fa24_q1_c_ii` (asks about α = 0.1/0.5/1.5 but only compares curve smoothness); `fa23_q2_c` (question text corrupted by PDF extraction and referring to an unshown previous part, kept as `recall` because the answer format is unambiguous — the closest item to `other/unclear`).

---

## 2. Difficulty — same rule for items and cards

**Rule:** an item or card is `advanced` if answering it takes **3 or more steps**; otherwise `basic`.

**One step** = one blank filled, one statement judged, or one line of algebra or arithmetic.

> **Count only steps you can see:** blanks and statements in the question, lines in the answer/solution. Never count work you assume happens in someone's head.

**Counting procedure.** Count the blanks, the True/False lines or checkboxes, and the numbered sub-parts that each carry their own answer — all visible in the question. Separately count the lines of algebra or arithmetic in the answer or solution. The step count is the larger of the two numbers, so that a blank filled by one line of algebra is one act, not two.

**Split on the 30: 9 advanced (30%), 21 basic (70%).**

| | advanced | basic | total |
|---|---|---|---|
| `recall` | 6 | 8 | 14 |
| `compute` | 2 | 8 | 10 |
| `code` | 1 | 5 | 6 |
| `other/unclear` | 0 | 0 | 0 |

Advanced: `sp24_q9_a`, `fa23_q1_a`, `fa23_q3_a`, `fa24_q6_e`, `fa24_q8_b_ii`, `sp23_q7_c`, `sp23_q7_e`, `sp25_q3_b`, `sp25_q4_d`.

**Change from the points rule:** four items drop from advanced to basic — `sp24_q1_a`, `fa23_q3_c`, `fa23_q3_d`, `fa24_q3_c_ii`. Each has one or two answer slots and little visible algebra, so the points they carried no longer count.

**Borderline items**

- Two steps, one below the line, and they would flip if the algebra behind each blank were counted separately: `fa23_q3_c` (two blanks, and the solution line "6+2+2+1 = 11 … 11 - 3 = 8" holds two arithmetic acts), `fa24_q1_d_ii` (two answers, where the first needs the excluded rows of both tables before they can be combined), `fa24_q7_c_ii` (one blank, two answer lines: the score, then the variance).
- Exactly three, on the line: `fa24_q8_b_ii` (three True/False statements). It is advanced on the count of statements alone; the linkage distances behind each statement are not counted, per the rule above.

**Known cost of dropping points.** The rule measures how many acts an answer contains, not how hard any one act is. `fa24_q3_c_ii` — a single regex blank, 2 points — is now `basic`, while `fa24_q6_e` — four True/False statements that many students answer by inspection — is `advanced`. **I am not sure** this is the ranking you want; if it is not, the fix is a second clause, not a new label.

---

## 3. Flashcards

Same labels, same rule, no special cases. A card has front = question, back = answer, so `recall` and `compute` read off the back directly.

| card front | card back | type | difficulty |
|---|---|---|---|
| "What does the granularity of a table mean?" | "What one row of the table represents." | `recall` | basic (1 statement) |
| "What is the variance of 0.5Z + 10 when Var(Z) = 525?" | "0.25 × 525 = 131.25" | `compute` | basic (1 arithmetic line) |
| "Write a pandas line giving the top 5 flavour–crust means." | "pies.groupby(['flavor','crust']).mean().head()" | `code` | basic (1 blank) |
| "Compute Var(K̄ − D̄) in terms of σ² and n, m." | five algebra lines | `compute` | advanced (≥3 lines) |

A multiple-choice item converted to a card keeps the label it had as an item: strip the options and the work needed is unchanged. That is the reason `choose` had to go.

---

## 4. All 30 items labelled

| item_id | type | difficulty | needs_figure |
|---|---|---|---|
| sp24_q1_a | recall | basic | no |
| sp24_q9_a | recall | advanced | yes |
| fa23_q1_a | recall | advanced | no |
| fa23_q2_c | recall | basic | no |
| fa23_q3_a | code | advanced | no |
| fa23_q3_c | compute | basic | no |
| fa23_q3_d | compute | basic | no |
| fa24_q1_c_ii | recall | basic | yes |
| fa24_q1_d_ii | compute | basic | no |
| fa24_q1_g_i | code | basic | no |
| fa24_q2_b_iii | code | basic | no |
| fa24_q3_c_ii | code | basic | no |
| fa24_q3_f | recall | basic | no |
| fa24_q3_h | recall | basic | no |
| fa24_q6_e | recall | advanced | no |
| fa24_q7_c_i | compute | basic | yes |
| fa24_q7_c_ii | compute | basic | yes |
| fa24_q7_c_iii | compute | basic | yes |
| fa24_q8_a_i | recall | basic | no |
| fa24_q8_b_ii | recall | advanced | no |
| fa25_q1_b_i | recall | basic | no |
| fa25_q1_d_ii | code | basic | no |
| fa25_q1_d_iv | code | basic | no |
| fa25_q6_c | compute | basic | no |
| sp23_q7_c | compute | advanced | no |
| sp23_q7_e | recall | advanced | no |
| sp25_q2_c_i | recall | basic | no |
| sp25_q3_b | compute | advanced | no |
| sp25_q4_c_iii | compute | basic | no |
| sp25_q4_d | recall | advanced | no |

`needs_figure` rule: `yes` only if the graded answer cannot be produced from the item's text alone — it depends on a plot, diagram, or table image. Mentioning a figure is not enough. Still 5 items: the PCA scatterplots (`sp24_q9_a`), the KDE bandwidth plots (`fa24_q1_c_ii`), and the three PCA-output questions (`fa24_q7_c_i`, `_ii`, `_iii`). Items that say "shown below" but are answerable from prose stay `no`.

---

## 5. Choices made

1. `recall` absorbs conceptual judgement, including plot reading with no arithmetic.
2. `fa24_q7_c_iii` kept as `compute` on the strength of its numeric output.
3. Steps counted as acts; a blank supported by one arithmetic line is one act, not two.
4. Step count taken from the larger of the question-side and answer-side counts, so tag-only items are not credited with unseen work.
5. `needs_figure` judged by the answer's information needs.

**Provenance.** The counts in this file come from reading `data/derived/dev_items.csv` (30 rows) directly; no script and no file in `results/` was written, which is a deliberate exception to AGENTS.md rule 3. To make every number reproducible, add `src/01_label_counts.py` and `results/label_counts.csv`.

---

## 6. Output reminder

**Allowed labels**

- `type`: `recall` | `compute` | `code` | `other/unclear`
- `difficulty`: `basic` | `advanced`
- `needs_figure`: `yes` | `no`

**Output format** — one row per item, no other values, no extra columns:

```
item_id, type, difficulty, needs_figure, evidence
```

`evidence` = words copied verbatim from the item that justify `type` and `needs_figure`, in quotes, max ~25 words. Example:

```
fa25_q1_d_ii, code, basic, no, "Fill in the blank below" / "SELECT ____(i)____ FROM teams WHERE ____(ii)____"
```

Anything you cannot defend from question plus answer alone goes to `other/unclear` with the reason in `evidence`, never to a best guess.
