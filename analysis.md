# Analysis

Flashcards from lecture slides, weighted by past exams. Individual AI project, 20595 Business Analytics (Bocconi, MSc DSBA).

This file is the analysis. It has three parts:

1. **The analysis on Data 100**: question, data, design, statistical procedure, the benchmarks I made by hand, results, and what they mean.
2. **How the agents work**: which agent does which part of the analysis, what it may touch, and how its output is checked.
3. **Generalisation and next steps**: a second course, a larger model, and what I would do next.

All limits are listed in one place, in [Appendix A](#appendix-a-limitations). The reflection is in `reflection.md`; every mistake is in `mistakes.md`.

Words used throughout:

- **Agent**: a language model that works in a loop. It reads files, uses tools (write a file, run a command) and decides its next step until its task is done.
- **pp**: percentage points of the held-out exam's total points.
- **Δ (delta)**: the weighted deck's expected score minus the unweighted deck's, in pp. A negative Δ means weighting made things worse.
- **κ (kappa)**: agreement between two labellers after removing the agreement they would reach by chance. 1 is perfect agreement and 0 is chance level.

---

## 1. The analysis on Data 100

### 1.1 Question and hypotheses

**Main question (Q1).** If you make flashcards from a course's slides, does it help to study more copies of the kinds of cards that past exams asked about most? To test this, I compared a deck weighted by the past exams' mix with an unweighted deck, on an exam neither deck was built from.

**Hypothesis H1.** The mix of question types repeats across exams, so studying more of the common types pays off.

**Second question (Q2).** Can the agents do the hard part, labelling cards and exam questions, about as well as I do by hand?

**Hypothesis H2.** The labeller agrees with my hand labels at κ ≥ 0.6.

The risk was named in `plan.md` before any run. The mix may change between years: newer exams are split into smaller parts. Also, some exam topics are not in the slides at all.

### 1.2 Data

- **Course.** UC Berkeley Data 100. The data is 25 lecture decks (Fall 2025) and 6 past finals with solutions, Spring 2023 to Fall 2025 (sp23, fa23, sp24, fa24, sp25, fa25). That makes 37 PDFs, each recorded with its SHA-256 hash (a fingerprint that changes if the file changes). The PDFs are never edited or renamed.
- **Unit of analysis.** A part-level exam item, for example question 3(b)(ii). The exams have 303 items worth 523 points. With the 5 honor-code points, every exam adds up to its stated total (528 in all). This is a built-in check that no part was lost when splitting.
- **Cards.** The card-writer agent wrote 779 cards from the slides: 750 in the first pass, plus 29 in a planned second pass on the longest lecture (L25, PCA). Each card cites its slide.
- **Labels.** Every card and exam item has a **type** (recall, compute, code, other) and a **difficulty** (basic, advanced). The labeller assigns both, following `codebook.md`. An item is advanced exactly when answering it takes 3 or more steps.
- **Coverage.** For every exam item, the examiner agent judges whether the cards answer it: **full**, **partial** or **none**. It also says which cards (`coverage.md`). Run 1 levels: full 93, partial 81, none 129.

Two things in the data shaped the design:

- The decks are mostly images, so figures and code output are lost in the text. Items that need a figure are flagged (`needs_figure`), and results are also shown without them.
- The exams test topics the Fall 2025 slides never teach, such as k-medians, bagging and a climate guest lecture. No deck made from these slides can reach every point (section 1.7, ceiling).

### 1.3 What is compared

There are six **rounds**. In each round, one exam is **held out**: kept aside and used only for scoring. The other five are the **building exams**. This tests "on an unseen exam" directly.

From the building exams, script 04 computes the **target mix**: the share of their points in each type × difficulty cell (4 types × 2 difficulties = 8 cells).

Script 05 builds decks, every one with the same budget of **1,558 copies** (2 × 779):

| Deck | Rule |
|---|---|
| Unweighted (the baseline) | 2 copies of every card |
| Weighted | Every card first gets 1 copy (the **one-copy floor**). The other 779 copies are shared out by the target mix: copies per cell = share × 779, split equally over the cards labelled in that cell. A cell with a share but no cards passes its copies to the other cells. |
| 100 placebo decks | Same rule, but with **random** cell shares (Dirichlet(1,…,1), seeds 1001–1100) instead of the exam mix |
| Extra decks | Weighted by type only (run d); weighted without the floor (run e) |

Worked example (round 1, Spring 2023 held out): in the weighted deck, the recall/advanced cell gets 234 copies, and it holds a single card. That is why the floor exists. Without it, 410–450 of the 709 recall/basic cards got 0 copies in every round. The floor was added after seeing the card counts per cell and before any score was computed. The rule as first written is kept as extra run (e).

### 1.4 How a deck is scored

The scores are **simulated expected scores**, not results from real students.

1. **Memory rule.** A card studied with m copies is remembered with probability

   p = 1 − (1 − r)^m

   with r = 0.6 for basic cards and 0.3 for advanced ones (the card's difficulty label). Example: a basic card with 2 copies gives 1 − 0.4² = 0.84.
2. **Item probability.** Each exam item is scored from the cards the examiner cited for it:
   - full coverage: the product of p over those cards;
   - partial coverage: (covered / needs) × that product;
   - none: 0.
3. **Expected score.** E is the sum over the held-out exam's items of points × item probability.
4. **Δ.** Δ = E(weighted) − E(unweighted), as a share of the held-out exam's points, in pp.

Example: take a 4-point item fully covered by two basic cards with 2 copies each. It is worth 4 × 0.84 × 0.84 ≈ 2.82 expected points.

### 1.5 Statistical procedure and decision rules

Every rule below was written in `plan.md` before the script that judges it existed, so no bar could be moved after seeing a result (this is called **pre-registration**). The git history lets you check the dates.

| Rule | Question | Procedure | Bar |
|---|---|---|---|
| **R1** | Does the weighted deck beat the unweighted one on unseen exams? | Δ on each of the 6 held-out exams | mean Δ > 0 **and** Δ > 0 in at least 4 of 6 rounds |
| **R2.b** | Does the exam mix beat random mixes? | Rank the weighted deck's 6-round mean Δ among the 100 placebo decks' 6-round means. This is an empirical null distribution, like a permutation test. | beats at least 95 of 100 (strictly higher mean Δ) |
| **R2** | Does the answer survive other learning speeds? | Repeat at r = 0.8/0.5 (faster) and 0.4/0.2 (slower) | the 6-round mean Δ has the same sign as the base setting in at least 2 of 3 |
| **R3** | Do the labeller's labels agree with mine? (H2) | Cohen's κ and macro-F1 on my 200 hand labels, for type and difficulty separately. The 95% interval for κ comes from a bootstrap: resample the items 1,000 times (seed 47) and take the middle 95% of the κ values. | κ ≥ 0.6 and F1 ≥ 0.7 = pass; κ 0.4–0.6 = partial; κ < 0.4 = fail |
| **R4** | Do the examiner's coverage levels agree with mine? | Exact agreement on my 30 blind judgements, plus κ with a bootstrap interval (1,000 resamples, seed 49) | at least 21 of 30 **and** κ ≥ 0.5 |

Formulas, in plain words:

- **κ = (p_o − p_e) / (1 − p_e)**. Here p_o is the share of items where we agree, and p_e is the share we would agree on by chance, given how often each of us uses each label.
- **Macro-F1**: for each label, F1 balances the items the model missed against the items it labelled wrongly. Macro-F1 is the plain average over labels.

Also reported, with no bar (fixed in advance, judged by no rule):

- the planned **extra runs**: (a) partial counted as none, (b) items needing a figure removed, (c) the same r for every card, (d) weighted by type only, (e) no one-copy floor;
- **in-sample** scores: decks scored on their own 5 building exams;
- the **ceiling**: the score if every card were remembered.

### 1.6 Benchmarks made by hand

The agents' outputs were measured against references that no agent produced:

| Benchmark | What I did, without AI | Used for |
|---|---|---|
| Codebook test | Drafted the codebook on 30 items, then labelled 20 other items blind and compared with the model before freezing it: type 20/20, difficulty 19/20 | Fixing the label definitions before real labelling |
| Hand labels | 120 exam items and 80 cards, drawn at random with fixed seeds, labelled before any model label existed | R3 |
| Coverage judgements | 30 exam items drawn at random (seed 48), each judged against its 15 shortlisted cards, following `coverage.md`, before any examiner run. My counts: full 5, partial 16, none 9 | R4 |
| Card check | 30 random cards read against their slide | Card quality |
| Independent recompute | `src/08_recompute.py`, written outside the agents (in the Claude chat) and sharing no code with scripts 04–06, rebuilds the decks and Δ | Checking the headline numbers |

The agents could not read any of these files: reads of `courses/*/hand/**` are denied by permission.

Some checks are simple enough to do by hand. They are shown in sections 1.7 and 1.8 so the reader can redo them: the 1/64 sign count, the spread of Δ, and the copy arithmetic.

### 1.7 Results

**Headline (R1): not met.** The weighted deck scored lower than the unweighted deck in all 6 rounds.

| Round | 1 | 2 | 3 | 4 | 5 | 6 | Mean (sd) |
|---|---|---|---|---|---|---|---|
| Δ (pp) | −7.68 | −4.54 | −7.50 | −3.39 | −5.41 | −7.85 | **−6.06** (1.89) |

![Δ per round](courses/data100/results/fig1_delta_by_round.png)

How sure is the sign? Two hand computations:

- **Sign count.** If weighting made no difference, each round's sign would be a coin toss, and 6 negatives out of 6 would happen with probability (1/2)⁶ = 1/64 ≈ 0.016.
- **Spread.** The mean is −6.06 with a standard error of 1.89 / √6 ≈ 0.77. A 95% t-interval (5 degrees of freedom) is about −8.0 to −4.1 pp. The whole interval is below zero.

Both are descriptive, not pre-registered tests. They also treat the rounds as independent, which they are not: each pair of rounds shares 4 building exams and all 779 cards. So read them as "the direction is clear", not as exact p-values.

**R2.b: not met.** The weighted deck beat only 68 of the 100 random-mix decks. The 95th percentile of the placebo means is −3.41 pp, and the weighted deck's −6.06 is below it. All 100 random decks also lost to the unweighted deck on their 6-round mean. So the exam mix did no better than reshuffling copies at random, and reshuffling copies away from an even spread always lost.

![Placebo means](courses/data100/results/fig2_placebo_means.png)

**R2: met, the wrong way.** Δ is negative at all three learning speeds: −6.06 (base), −4.93 (faster), −4.35 (slower). The sign does not depend on how fast students are assumed to learn, and it is the sign that goes against H1.

**Extra runs.** None changes the sign:

| Run | Mean Δ (pp) |
|---|---|
| Headline | −6.06 |
| (a) partial coverage counted as none | −3.81 |
| (b) items needing a figure removed | −5.73 |
| (c) same r = 0.6 for every card | −6.48 |
| (d) weighted by type only | −3.69 |
| (e) no one-copy floor | −19.57 |
| In-sample (scored on the 5 building exams) | −6.42 |

**Ceiling.** Even if every card were remembered (p = 1), the cards reach only **34–45%** of each exam's points. The rest is not covered by any card.

![Expected score and ceiling](courses/data100/results/fig4_score_and_ceiling.png)

### 1.8 Why the weighted deck loses

There are three reasons, from the strongest to the weakest.

**1. Each extra copy adds less than the one before (diminishing returns).** With r = 0.6:

| Copies | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| p | 0.60 | 0.84 | 0.94 | 0.97 |

Take one copy from card A and give it to card B, both starting at 2. A drops by 0.24 and B gains only 0.10. The move pays only if B is about 2.5 times as likely to be needed on the exam as A. Past exams rarely give that much certainty about which card the next exam needs.

**2. The labels give the weighting almost nothing to aim at.** The labeller called only 2 of the 779 cards advanced, against 102 of the 303 exam items. So the advanced share of the mix lands on 2 cards, and one of them (L17_C30) is cited by no exam item at all. Meanwhile the weighted deck drops 569 recall/basic cards from 2 copies to 1.

In some rounds the weighted deck did put more of its copies on cards the held-out exam needs: up to 19.0%, against at most 5.9% for the unweighted deck. It still lost, because hundreds of other needed cards fell to one copy.

**3. The slides cap every deck.** With 55–66% of each exam out of reach of any card, weighting can only move points inside the covered part.

The in-sample result (−6.42 pp, on the very exams the mix was built from) rules out the explanation `plan.md` expected first, that the mix changes between years. The loss comes from how copies are spread over cards, not from the mix moving.

**Is the result built into the memory rule?** Partly, and it is worth saying plainly. With a rule where each extra copy adds less, an even spread is favoured before looking at any data. But only up to a point: moving copies pays as soon as the past exams point at the right cards strongly enough (about 2.5 times more likely to be needed, as above). So the test really asks whether the past exams' type × difficulty mix gives that much targeting. It did not, not even in-sample. The weighted deck did aim better (up to 19.0% of its copies on needed cards, against at most 5.9%), but not enough to pay for the hundreds of needed cards that fell to one copy. A rule where every copy adds the same would favour concentrating copies; it was not tested.

### 1.9 How far the inputs can be trusted

The headline uses the agents' labels and coverage, so their quality bounds what the headline means.

| Input | Check | Result |
|---|---|---|
| Labels, pooled 200 items (R3) | κ and macro-F1 vs my labels | **Pass**: type κ 0.733 (0.642–0.820), F1 0.847; difficulty κ 0.678 (0.553–0.791), F1 0.837 |
| Labels, exam items only (120) | same | type κ 0.922, difficulty κ 0.838: good |
| Labels, cards only (80) | same | type κ 0.297, difficulty κ 0.000: **fail** on both. The model calls 91% of all cards recall and none of my 80 advanced. I call 59% recall, 32.5% compute, 9% code, and 16 of 80 (20%) advanced. |
| Coverage (R4) | agreement and κ vs my 30 judgements | **Not passed**, narrowly: 20/30 (bar 21), κ 0.483 (0.250–0.728; bar 0.5). Where both of us said covered, the cited cards overlap 0.74 (Jaccard: shared cards ÷ all cards cited). |
| Repeatability (run 2) | the same agents in fresh sessions | labels 42/42 the same; coverage level 21/30 the same |
| Card content | 30 random cards vs their slide | 28 correct, 2 add something the slide does not say, 0 wrong |
| Headline arithmetic | `08_recompute.py` | PASS: every round within 0.0005 pp |

R3 passed on the pool because the exam items agree almost perfectly. The cards, on which the weighted decks are built, failed. The pooled bar hid this; it is mistake #36, and the rule should have had a bar for each part. Part of the gap is the codebook's own. It does not say whether the items of a list in a card's answer are separate steps. I counted them as steps; the model almost never gave a card 3 or more steps (it labelled 2 of 779 cards advanced).

Coverage is the noisiest input: it changed on 9 of 30 items between two runs at temperature 0. It moves the size of Δ (from −3.81 to −6.06 between runs (a) and the headline), not its sign.

### 1.10 Interpretation

**What the result says.** On Data 100, inside the memory model above, the result is as follows.

- Giving extra copies according to the past exams' type × difficulty mix, with a one-copy floor and the agents' card labels and coverage, lowered the expected score on an unseen exam by about 6 pp compared with two copies of every card.
- This held in every round, at every learning speed, in every planned variant, and even on the exams the mix was built from.
- The real exam mix did no better than random mixes.

**Answers to the two questions.**

- **Q1 / H1: not supported here.** Weighting by the exam mix did not help, and spreading study evenly over the cards was better in every comparison made.
- **Q2 / H2: supported for exam items, not for cards.** The labeller labels exam questions about as well as I do (κ 0.92 on type). It does not label cards the way I do (κ 0.30 and 0.00). Coverage judgements are usable but noisy.

**What the result does not say.**

- It does not say real students would score 6 pp less. The scores are simulated from an assumed memory rule.
- It does not say past exams carry no useful information. It tests one use of them, weighting by type × difficulty, with these card labels. Weighting by better card labels, or by specific topics, was not tested.
- It does not pin down the size of the loss. The size moves with the coverage and memory assumptions (−3.7 to −6.5 pp in the variants with the floor); only the sign is stable.
- It does not cover other courses on its own (see section 3).

**Plain advice the result supports.** With cards made from these slides, spread study evenly over all the cards rather than piling repeats onto the types past exams favour. Also remember that the slides alone cover less than half of an exam.

Every limit of this analysis is listed in [Appendix A](#appendix-a-limitations).

---

## 2. How the agents work

### 2.1 Who does what

Scripts do every step that can be computed, with the same output every run. Agents do only the three steps that need reading, one lecture or one batch per call, so each call is small and can be checked.

| Part of the analysis | Done by | Input | Output | Checked by |
|---|---|---|---|---|
| PDFs to text, red answers tagged | script 01 | 37 PDFs | text files | hashes; byte-identical reruns |
| Split exams into items | script 02 | exam text | 303 items with points | points add up to each exam's total |
| Write cards | **card-writer agent** | one lecture's text | 5–30 cards, each with its slide | 03a hard checks (fields, ids, quoting); my 30-card check |
| Label cards and items | **labeller agent** | one batch of 20 rows (cards and items mixed) | type, steps, difficulty, needs_figure, quoted evidence | 03 hard checks (ids and order, allowed values, difficulty = steps ≥ 3, evidence word for word); R3 |
| Shortlist cards per item | script 03g | items, cards | the 15 cards closest to each item (TF-IDF: cards sharing the item's most distinctive words rank first) | — |
| Judge coverage | **examiner agent** | 10 items, each with its 15 cards | full / partial / none, needs, covered, up to 3 card ids, evidence | 03i hard checks (cited cards inside the 15, level matches needs/covered, evidence word for word); R4 |
| Mix, decks, scores, verdicts | scripts 04–06 | labels, coverage, points | Δ, R1, R2, R2.b | 08 independent recompute |
| Agreement | scripts 07, 07b | model vs my labels | R3, R4 | hand-checked κ and F1 code (21 worked examples) |
| Run the whole order | **coordinator agent** (version 2) | a zip of PDFs, or a course folder | every stage, `progress.md`, a plain-language report | the checks below |

The scripts in `src/` were written by OpenCode agents in Plan mode and then Build mode. I approved each plan and read each script before it ran. The exception is 08, written in the Claude chat so that it shares nothing with the code it checks.

### 2.2 The pseudo-structure of a run

Version 2 runs everything with one command in OpenCode: `/run-pipeline full "<zip>" <course>`. The coordinator follows the `run-pipeline-full` skill (a **skill** is a file of instructions an agent loads for one kind of task):

```
setup:   a script unpacks the zip into courses/<course>/raw/ ;
         the coordinator proposes course.json in plain words ; asks about hand labels
for each stage in the fixed order (about 30 stages):
    if stage is a script:   uv run python src/NN_*.py
    if stage is an agent:   for each lecture or batch:
                                call the sub-agent (card writer / labeller / examiner)
                                with a fixed message and the input path
    check the stage (checking-results skill):
        exit code, row counts, the hard-check script for agent files,
        fingerprint of every file outside courses/<course>/
    if a check fails:
        agent batch -> rerun that batch once; fails again -> stop and report
        anything else -> stop and report
    write one line to progress.md
end:     plain-language block: where the cards and results are, what each verdict means
```

A **sub-agent** is an agent started by another agent for one narrow task. Each one starts with a fresh history and sees only its input and its own instructions.

### 2.3 What each agent may touch

**Permissions** are the tools and paths an agent is allowed to use. OpenCode enforces them, so they do not depend on the agent following instructions. The rule is deny everything, then allow only what the step needs.

| Agent | Reads | Writes | Runs |
|---|---|---|---|
| Card writer | the slide text and the card files | the card files and `card_counts.csv` | nothing (no shell) |
| Labeller | `codebook.md`, its skill, the label batches | the label files (refuses to overwrite) | nothing |
| Examiner | `coverage.md`, its skill, the examiner batches | the coverage files (refuses to overwrite) | nothing |
| Coordinator | the course folder and the pipeline skills, **except** my hand labels and judgements (`courses/*/hand/**`, `hand_labels*`, `*_me.csv`, `check_*`) | `course.json` at setup, and its run folder (`runs/full/**`, which holds `progress.md`) | only `uv run python src/*.py`, `git status`, `git diff`; chained or redirected commands denied; may start only the three working agents |

The coordinator cannot label or judge by itself, because it is not given those skills. In run 1, before the coordinator existed, each labeller and examiner call was started from a **runner** agent with no tools at all (`/label`, `/examine`). This followed the main agent changing things it was not asked to change (mistakes #19–#26).

OpenCode cannot limit an agent to one course folder. So the fingerprint check after every stage keeps a run inside its course: a check does the job, not a permission.

### 2.4 Why it is built this way

- **Limit tools, not instructions.** Written rules did not stop an agent from acting on its own; removed tools did.
- **Every agent output is checked by a script before use.** Agents copied wrong ids and left commas unquoted (#14, #29, #48, #50–#52). The hard checks caught every case before it reached a result.
- **State lives in files.** Long sessions compact (summarise their own history and lose detail). So the plan, the progress file and the run records are what a restart reads.
- **Verdicts come from files and tool records, never from an agent's summary.** Agents sometimes report more success than their files show (#40, #51).

Model and version for every session: `logs/sessions/index.csv`. Per stage: `plan.md`, "Model and version". The working agents and the coordinator ran on DeepSeek V4.1 Flash 1017 at temperature 0 (temperature 0 = the model always picks its most likely next word, for repeatability).

---

## 3. Generalisation and next steps

### 3.1 A second course and a larger model

| Run | Course · model | Cards | R1: mean Δ, rounds positive | R2.b | Ended |
|---|---|---|---|---|---|
| Run 1 | Data 100 · DeepSeek V4.1 Flash | 779 | −6.06 pp, 0 of 6 | 68/100 | complete |
| V2-B | QST101 · DeepSeek V4.1 Flash | 137 | −10.05 pp, 0 of 3 | 53/100 | complete on try 4 |
| Run 4 | QST101 · DeepSeek V4 Pro | 122 | −14.61 pp, 0 of 3 | 52/100 | complete on attempt 3 |
| Run 3 | Data 100 from zero · DeepSeek V4.1 Flash | 770 | not reached | not reached | stopped at stage 22 |

- **QST101** is a synthetic statistics course made with ChatGPT, which was told nothing about this pipeline. It has 5 lectures and 3 finals in a different format ("(2 points)" tags, answers after "Answer:", other headers). Its answer key gives each exam item a type, a difficulty and its covering slides. I kept the key out of the run and did not open it until the run was over.
- **Against the key**, the agents did well on exam items:
  - type 45/48 (κ 0.87), difficulty 42/48 (κ 0.67), covered or not 45/48 (κ 0.77);
  - all 6 difficulty misses are advanced items labelled basic, because the codebook's "3 or more steps" is stricter than the key's idea of advanced;
  - the 3 items wrongly judged uncovered had their right card outside the 15 the examiner was shown.
- **Making it run** on QST101 took four tries, and each stop exposed something built around Data 100: a flat zip (#45), headers and page footers the splitter did not know (#46), and unquoted commas again (#48). By the plan's own bar (one session, no hand action), V2-B is not a pass. It is a complete run after three fixes the test itself found.
- **Run 4** gave the three working agents a larger model of the same family (DeepSeek V4 Pro), at its default setting, and changed nothing else. It gave the same answer and disagreed with the key on the same items (the same 3 types, 5 of the 6 difficulties). It still cited one card from outside an item's 15 (#52). So those disagreements come from the codebook and the shortlist, not from model size. Run 4 changed two things at once (size and setting) on one small course, so this suggests rather than proves.
- **Run 3** rebuilt Data 100 from the PDFs with the one command. It stopped at the coverage stage when the examiner cited a card outside an item's 15 twice on the same item. That was the rule fixed in advance.
- **Run 5** (Data 100 with V4 Pro) was not run, for time.

**What generalises.** The direction of the result (weighting by the exam mix loses) held on both courses and with both models. The agents' reliability pattern also held: good on exam items, noisy on coverage, safe only inside hard checks. The size of Δ did not stay the same, and with 3 rounds per QST101 run it is not pinned down.

### 3.2 Next steps

In the order I would do them:

1. Have each agent run the same hard checks on its own file before it reports, and let a script attach the ids. Then the id-copying errors (#29, #50–#52) cannot reach the checks at all.
2. Give the examiner candidate cards found by more than shared words, and measure how often the right card is missing from its list.
3. Write a clearer step rule for card answers, relabel the cards, and rerun the weighting, only on labels that pass their own bar.
4. Check the memory rule against real study data before reading the size of Δ as more than a direction.

---

## Appendix A: Limitations

**What the scores are**

1. **Simulated, not measured.** Scores are expected scores from an assumed memory rule, p = 1 − (1 − r)^m, with assumed rates. No student studied these decks. The rule also treats cards as independent, and an item's probability as the product over its cited cards.
2. **The direction is robust, the size is not.** Δ ranges from −3.7 to −6.5 pp across the variants with the floor, and is −19.6 pp without the floor.

**What the weighting was built on**

3. **Card labels fail against mine.** Card labels have κ 0.30 on type and 0.00 on difficulty. The weighted decks are built on them, so the result is about weighting by these labels.
4. **The pooled bar hid the failure.** R3 passed on the pooled 200 items. So the plan's fallback, recomputing Δ with my labels, was never triggered, and Δ was not recomputed with my card labels (mistake #36).
5. **The step definition is ambiguous.** The codebook does not say whether the items of a list in a card's answer are separate steps. The `steps` column itself varies between runs even when the label does not.
6. **The one-copy floor was added late.** It was added after seeing the card counts per cell, though before any score. The rule as first written is reported as run (e).

**Coverage**

7. **Coverage is noisy.** R4 was not passed (20/30, κ 0.48), and coverage repeated on only 21 of 30 items in run 2.
8. **The examiner sees only 15 cards per item, ranked by shared words (TF-IDF).** A right card outside them counts as not covering the item. On QST101 this caused all 3 wrong "uncovered" verdicts.
9. **Cited cards are capped at 3.** 26 items cite fewer cards than their `covered` count, which makes those items slightly easier to score.
10. **Answer texts are missing or empty for a few items.** 4 fa24 items have no answer text, because a combined solution block was not split. Two items have needs = 0 and are scored as none. Some items had part of their answer cut off by the split, which leans them towards partial.

**The data**

11. **The slides reach only 34–45% of each exam.** Some exam topics are not in the Fall 2025 slides, and exams are from 2023–25 while the slides are from 2025.
12. **Figures and code output are lost in the text conversion.** Items needing a figure are flagged and also removed in run (b), but cards cannot show figures.

**The evidence base**

13. **The numbers are small.** There are 6 rounds, and they are not independent: they share building exams and all cards. The other samples are small too: 30 coverage judgements, 80 hand-labelled cards and 30 checked cards. The 1/64 and the t-interval in 1.7 are descriptive, not exact p-values.
14. **There is one human rater: me.** My labels are a reference, not ground truth. Nobody else labelled the same items, so my own consistency is not measured.
15. **Some rule details were added after a preview.** These are R4's details, after a preview of 19/30, and the R3 "partial" clause, after the 07 run. Both are marked in `plan.md`, and neither changes a verdict. Scripts 10 and 11 (value summary, figures) were added after the results and judge nothing.
16. **Temperature 0 does not make agents deterministic.** Coverage changed on 9 of 30 items between two fresh runs.

**Generalisation and inputs**

17. **Generalisation is thin.** It rests on one synthetic course: 48 items, 3 rounds, made by another model. It also rests on one larger model of the same family, run at a different setting (two changes at once). Run 3 stopped at stage 22 and run 5 was not run. So whether a full rerun of Data 100 from the PDFs reproduces run 1's verdicts is still open.
18. **Some input formats are not supported.** These are zips with all PDFs in one folder, scanned PDFs, exams without a solutions file, and answers marked only by bold text. The hand-label mode is tested on Data 100 only (`RUN.md`, "Known limits").
