# Value summary (exploratory)

Made by `src/10_value_summary.py`. Added on 12/02/2026, after the main results were known; it tests nothing. Every number below comes from the files named in the script's docstring.

## 1. Cards made from the slides vs what the exams ask

Cards: 779. Exam items: 303 items, 523 points over 6 exams. All shares below use the model's labels (`labels.csv`), except the column with my labels.

How far to trust them (`results/agreement.csv`, model vs my hand labels): exam items type kappa 0.92 (95.0% agree, n = 120); cards type kappa 0.30 (68.8% agree, n = 80); cards difficulty kappa 0.00. So the exam-point shares are reliable, the card shares are not.

| type | cards (model) | % of cards (model) | % of cards, my labels on 80 random cards [95% CI] | % of exam points (model) |
|---|---|---|---|---|
| code | 24 | 3.1 | 8.8 [4-17] | 25.5 |
| compute | 45 | 5.8 | 32.5 [23-43] | 31.5 |
| recall | 710 | 91.1 | 58.8 [48-69] | 43.0 |

| difficulty | cards (model) | % of cards (model) | % of cards, my labels on 80 random cards [95% CI] | % of exam points (model) |
|---|---|---|---|---|
| advanced | 2 | 0.3 | 20.0 [13-30] | 45.0 |
| basic | 777 | 99.7 | 80.0 [70-87] | 55.0 |

On the same 80 cards the model says code 2, compute 6, recall 72; I say code 7, compute 26, recall 47. The model labels far more cards recall and far fewer advanced than I do. Per-exam shares are in `results/type_mix.csv`.

## 2. Card quality (check 3)

30 cards drawn at random (seed 2026) and checked by me against their slide: ok 28, outside 2 (`results/card_check_sample.md`; ok = matches the slide, outside = adds something the slide does not say, wrong = contradicts it).

## 3. Time to make the deck

Production run: 26 card-writer sessions on DeepSeek V4.1 Flash 1017, 779 cards from 25 lecture files. Session time 70 min in total (median 2.6 min per session); 111 min from the first session's start to the last one's end, my checks between lectures included. Before that, 4 test sessions on Flash Free (not counted).

Not measured: how long writing the cards by hand would take. Any comparison with hand-writing is an assumption, not a result.
