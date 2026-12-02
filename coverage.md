# Coverage rules v1 (frozen) — 12/01/2026

Written before my blind coverage judgements and before any examiner run. Used by me (30 items, `courses/data100/hand/hand_coverage_items_me.csv`) and by the examiner agent (all 303 items). Labels in `codebook.md` are not used here.

**The question:** a student has studied the flashcards shown for this exam item (its 15 shortlisted cards) and nothing else. Do those cards give the knowledge the graded answer needs?

Judge from the text only: the item's question and answer, and the cards' front and back. No outside knowledge of the course. A card that is not among the item's 15 shortlisted cards cannot be cited.

## 1. Levels

### `full`
One card, or up to 3 cards together, state the fact, definition, rule, formula or code pattern that the graded answer depends on, so that a student who knows those cards could produce the answer without new knowledge.
- Working with numbers or names given in the item counts as covered: the card gives the formula, the item gives the numbers.
- Every part of the answer must be covered: every blank, every True/False line, every checkbox statement.

### `partial`
The cards cover some of what the answer needs, but not all of it.
- Some blanks, lines or statements are covered and others are not.
- Or a card covers the right idea in general, but the answer depends on a specific detail, method or condition that no card states.

### `none`
No card states anything the answer needs.
- **Shared words are not coverage.** A card that uses the same words ("cluster", "gradient", "variance") but is about a different idea counts as `none`.
- Topics that no lecture card mentions (for example a guest lecture's dataset) are `none`.

## 2. How to decide

1. Read the answer first: it shows what knowledge the graded answer actually uses.
2. List what the answer needs: one item per blank, line or statement, plus any rule or formula it applies.
3. For each need, look for a card that states it. A card counts only for what it says, not for what it suggests.
4. All needs covered → `full`. Some → `partial`. None → `none`.
5. Unsure between two levels → take the lower one.
6. An item whose answer depends on a missing figure or table: judge the knowledge needed to read it, not the figure itself.
7. Count only this item's own needs (the same "this item only" rule as in `codebook.md`): ignore blanks and solutions of other sub-parts printed with it.

## 3. Output

One row per item:

```
item_id, coverage, card_ids, evidence
```

- `coverage`: `full` | `partial` | `none`
- `card_ids`: the cards that give the coverage, best first, at most 3, separated by `;`. Empty for `none`.
- `evidence`: for `full` and `partial`, words copied word for word from the cited cards (at most 2 spans joined by " / ", at most 25 words). For `none`, a short reason in your own words.

## 4. Worked examples

These three items are not in my 30-item hand set and not in examiner batch 1.

**`sp23_q7_c` → `full`**, cards `L17_C21;L17_C23`
Asks for Var(B) with B = 0.5Z + 10; the answer uses Var(aX + b) = a²Var(X), then Var(X + Y) = Var(X) + Var(Y) for independent X and Y.
- `L17_C21` states the first rule; `L17_C23` states the second, including the independent case. Both needs covered.
- Evidence: `Var(aX + b) = a^2 Var(X) / Var(X + Y) = Var(X) + Var(Y)`

**`sp24_q10_b` → `partial`**, card `L24_C08`
Select all correct statements; the answer ticks A (where k-Means centers start can change the result) and D (the linkage type in agglomerative clustering can change the result).
- `L24_C08` says different starting placements lead to different final clusters: this covers A, and shows why B and C are wrong.
- No card says the choice of linkage changes the result. `L24_C17` and `L24_C18` define linkages, but defining them is not stating D. One need uncovered.
- Evidence: `different starting placements lead to different final clusters`

**`sp23_q12_a` → `none`**
Asks what a plot of CO₂ levels over time shows (guest lecture on climate data).
- The shortlisted cards share only general words ("data", "increase"); none is about CO₂ or this dataset.
- Evidence: `no card about CO2 levels or this dataset`
