# Value summary (exploratory)

Made by `src/10_value_summary.py`. Added on 12/02/2026, after the main results were known; it tests nothing. Every number below comes from the files named in the script's docstring.

## 1. Cards made from the slides vs what the exams ask

Cards: 137. Exam items: 48 items, 180 points over 3 exams. All shares below use the model's labels (`labels.csv`).

**model labels not checked against a human**

| type | cards (model) | % of cards (model) | % of exam points (model) |
|---|---|---|---|
| code | 2 | 1.5 | 8.3 |
| compute | 23 | 16.8 | 76.1 |
| recall | 112 | 81.8 | 15.6 |

| difficulty | cards (model) | % of cards (model) | % of exam points (model) |
|---|---|---|---|
| advanced | 0 | 0.0 | 28.3 |
| basic | 137 | 100.0 | 71.7 |

Per-exam shares are in `results/type_mix.csv`.

## 2. Card quality (check 3)

Not measured: `results/card_check_sample.md` is not present.

## 3. Time to make the deck

Not measured: `session_logs` is not set in `course.json`, so the card-writer session times were not read.
