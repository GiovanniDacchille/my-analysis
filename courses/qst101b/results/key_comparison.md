# Agent outputs vs answer key: qst101b

Descriptive, no bar. The key is one judgement (made with another model), not the truth.

Items: 48; ids identical in items.csv and the key.

Points per item (02_split_items vs key): 48/48 the same.

## Labeller (exam items)

| field | agree | share | kappa |
|---|---|---|---|
| type | 45/48 | 0.938 | 0.871 |
| difficulty | 42/48 | 0.875 | 0.673 |

Confusion (key → model):
- type: code→code 4, code→compute 2, compute→compute 31, compute→recall 1, recall→recall 10
- difficulty: advanced→advanced 9, advanced→basic 6, basic→basic 33

Disagreements:
- 2024_q1_c: type key code, model compute (steps 0)
- 2024_q2_d: type key compute, model recall (steps 1)
- 2025_q3_d: type key code, model compute (steps 2)
- 2023_q2_d: difficulty key advanced, model basic (steps 1)
- 2023_q4_c: difficulty key advanced, model basic (steps 2)
- 2024_q3_b: difficulty key advanced, model basic (steps 1)
- 2024_q4_b: difficulty key advanced, model basic (steps 2)
- 2025_q4_b: difficulty key advanced, model basic (steps 2)
- 2025_q4_c: difficulty key advanced, model basic (steps 2)

## Examiner (coverage)

Covered or not (the key has no full/partial): 45/48 agree, kappa 0.765.
Key → examiner: covered→full 33, covered→none 3, covered→partial 6, none→none 6.

Where both say covered, the cited cards come from a key slide in 38/39 items.
- 2024_q2_b: key slides [('L02', 7)], cited cards' slides [('L02', 9)]

Items the key covers but the examiner judged none, with the shortlist check:
- 2023_q2_d: cards from the key slides ['L02_C12', 'L02_C13', 'L02_C22', 'L02_C23', 'L02_C24']; of these in the item's shortlist: none
- 2025_q2_a: cards from the key slides ['L02_C08', 'L02_C09', 'L02_C10', 'L02_C11']; of these in the item's shortlist: ['L02_C09']
- 2025_q3_b: cards from the key slides ['L03_C09', 'L03_C10', 'L03_C11']; of these in the item's shortlist: ['L03_C11']

## Card labels (no key for cards)

Cards: 137; type code 2, compute 23, recall 112; difficulty basic 137.
