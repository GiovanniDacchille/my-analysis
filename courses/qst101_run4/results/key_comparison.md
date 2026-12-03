# Agent outputs vs answer key: qst101\_run4

Descriptive, no bar. The key is one judgement (made with another model), not the truth.

Items: 48; ids identical in items.csv and the key.

Points per item (02\_split\_items vs key): 48/48 the same.

## Labeller (exam items)

|field|agree|share|kappa|
|-|-|-|-|
|type|45/48|0.938|0.871|
|difficulty|42/48|0.875|0.673|

Confusion (key → model):

* type: code→code 4, code→compute 2, compute→compute 31, compute→recall 1, recall→recall 10
* difficulty: advanced→advanced 9, advanced→basic 6, basic→basic 33

Disagreements:

* 2024\_q1\_c: type key code, model compute (steps 1)
* 2024\_q2\_d: type key compute, model recall (steps 1)
* 2025\_q3\_d: type key code, model compute (steps 1)
* 2023\_q1\_c: difficulty key advanced, model basic (steps 2)
* 2023\_q2\_d: difficulty key advanced, model basic (steps 1)
* 2023\_q4\_c: difficulty key advanced, model basic (steps 2)
* 2024\_q3\_b: difficulty key advanced, model basic (steps 1)
* 2024\_q4\_b: difficulty key advanced, model basic (steps 2)
* 2025\_q4\_c: difficulty key advanced, model basic (steps 1)

## Examiner (coverage)

Covered or not (the key has no full/partial): 45/48 agree, kappa 0.765.
Key → examiner: covered→full 32, covered→none 3, covered→partial 7, none→none 6.

Where both say covered, the cited cards come from a key slide in 37/39 items.

* 2023\_q4\_b: key slides \[('L04', 4), ('L04', 7)], cited cards' slides \[('L04', 8)]
* 2025\_q4\_b: key slides \[('L05', 4), ('L05', 6), ('L05', 7)], cited cards' slides \[('L04', 4), ('L04', 6), ('L05', 8)]

Items the key covers but the examiner judged none, with the shortlist check:

* 2024\_q1\_a: cards from the key slides \['L01\_C01', 'L01\_C02', 'L01\_C03', 'L01\_C04']; of these in the item's shortlist: none
* 2025\_q2\_a: cards from the key slides \['L02\_C08', 'L02\_C09', 'L02\_C10', 'L02\_C11', 'L02\_C12']; of these in the item's shortlist: \['L02\_C09']
* 2025\_q3\_b: cards from the key slides \['L03\_C07', 'L03\_C08', 'L03\_C09', 'L03\_C10']; of these in the item's shortlist: \['L03\_C10']

## Card labels (no key for cards)

Cards: 122; type code 1, compute 16, recall 105; difficulty advanced 2, basic 120.

