# Value summary (exploratory)

Made by `src/10_value_summary.py`. Added on 12/02/2026, after the main results were known; it tests nothing. Every number below comes from the files named in the script's docstring.

## 1. Cards made from the slides vs what the exams ask

Cards: 122. Exam items: 48 items, 180 points over 3 exams. All shares below use the model's labels (`labels.csv`).

**model labels not checked against a human**

| type | cards (model) | % of cards (model) | % of exam points (model) |
|---|---|---|---|
| code | 1 | 0.8 | 8.3 |
| compute | 16 | 13.1 | 76.1 |
| recall | 105 | 86.1 | 15.6 |

| difficulty | cards (model) | % of cards (model) | % of exam points (model) |
|---|---|---|---|
| advanced | 2 | 1.6 | 27.8 |
| basic | 120 | 98.4 | 72.2 |

Per-exam shares are in `results/type_mix.csv`.

## 2. Card quality (check 3)

Not measured: `results/card_check_sample.md` is not present.

## 3. Time to make the deck

Not measured: `session_logs` is not set in `course.json`, so the card-writer session times were not read.
