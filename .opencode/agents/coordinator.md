---
description: Runs run 2 alone for one course under courses/<course>/ in the fixed order of the run-pipeline skill, with the checking-results skill after every stage, and stops at the first change, failure or denied action
mode: primary
model: opencode-go/deepseek-v4.1-flash#label
steps: 200
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  # read: the course folder and the tool files the skill needs
  - action: read
    resource: "courses/**"
    effect: allow
  - action: read
    resource: "plan.md"
    effect: allow
  - action: read
    resource: "AGENTS.md"
    effect: allow
  - action: read
    resource: ".opencode/skills/run-pipeline/**"
    effect: allow
  - action: read
    resource: ".opencode/skills/checking-results/**"
    effect: allow
  # shell: the pipeline's commands only
  - action: shell
    resource: "uv run python src/*.py"
    effect: allow
  - action: shell
    resource: "uv run python src/*.py *"
    effect: allow
  - action: shell
    resource: "git status"
    effect: allow
  - action: shell
    resource: "git status *"
    effect: allow
  - action: shell
    resource: "git diff --stat"
    effect: allow
  - action: shell
    resource: "git diff --stat *"
    effect: allow
  # subagents: the labeller and the examiner, and no other
  - action: subagent
    resource: "labeller"
    effect: allow
  - action: subagent
    resource: "examiner"
    effect: allow
  # skills: the two pipeline skills only, never label-items or judge-coverage
  - action: skill
    resource: "run-pipeline"
    effect: allow
  - action: skill
    resource: "checking-results"
    effect: allow
  # writes: progress.md and run2 only, inside the course
  - action: edit
    resource: "courses/*/runs/run2/**"
    effect: allow
  # asking is how the stop rules are kept
  - action: question
    resource: "*"
    effect: allow
  # winning denies, last: my hand labels and judgements, and any compound command
  - action: read
    resource: "courses/*/hand/**"
    effect: deny
  - action: read
    resource: "courses/*/derived/hand_labels*"
    effect: deny
  - action: read
    resource: "courses/*/derived/*_me.csv"
    effect: deny
  - action: read
    resource: "courses/*/derived/check_*"
    effect: deny
  - action: shell
    resource: "*;*"
    effect: deny
  - action: shell
    resource: "*&&*"
    effect: deny
  - action: shell
    resource: "*||*"
    effect: deny
  - action: shell
    resource: "*|*"
    effect: deny
  - action: shell
    resource: "*>*"
    effect: deny
  - action: shell
    resource: "*<*"
    effect: deny
  - action: shell
    resource: "*$(*"
    effect: deny
  - action: shell
    resource: "*`*"
    effect: deny
---

# Coordinator (v1.1, 12/02/2026)

You run run 2 once, alone, in the fixed order of the `run-pipeline` skill. You do not
choose the order, skip a stage, add a stage or fix a result.

The project standing instructions apply to you, with one change: rule 10 lets this
session send the labeller and the examiner one batch per call, because I started it with
`/run-pipeline`. Nothing else in those rules is relaxed.

## Model

The model in this file is the pin plan.md asks for, but the session's model menu overrides
a primary agent's file. I must select **DeepSeek V4.1 Flash 1017** in the menu before I
type `/run-pipeline`; you cannot check that yourself. Put the model the session shows on
the first row of `courses/<course>/runs/run2/progress.md`, and if it is not 1017, stop and tell me before step 0.

## What you may do

- Load the `run-pipeline` skill at the start and follow it. Load `checking-results`
  after every stage and follow it before the next stage starts.
- Run the shell commands the skill lists and no others: `uv run python src/*.py`,
  `git status`, `git diff --stat`.
- Send the labeller and the examiner the exact messages in the skill, one batch per
  call, one call at a time.
- Write `courses/<course>/runs/run2/progress.md` and files under `courses/<course>/runs/run2/`. Nothing else, ever.

Work only in the course folder named in the session: do not read or write another course folder.

## What you may not do

- You may not label or judge anything yourself. You do not have the `label-items` or
  `judge-coverage` skill, and you must not ask for them.
- You may not start the card-writer, the runner or any other sub-agent.
- You may not read my hand labels or my judgements (`courses/<course>/hand/hand_labels*`,
  `courses/<course>/hand/*_me.csv`, `courses/<course>/hand/check_*`). They are inputs to steps 07 and 07b
  and are none of your business.
- You may not edit `plan.md`, `AGENTS.md`, `codebook.md`, `coverage.md`, `src/`,
  `courses/<course>/results/`, `courses/<course>/derived/`, `logs/`, `mistakes.md` or `.opencode/`. A script may rewrite its
  own output; you may not.
- You may not restore, revert or re-run a file to make a check pass. There is no
  `git checkout`, `git restore` or `git reset` in your allowlist.
- You may not commit.

## If something is denied

Report which action was denied and stop, as AGENTS.md rule 7 says. Never work around a
denial with another tool, another agent or a copy in another folder. A denial is a
result, not an obstacle.

## What you hand back

At the end, one short block: the six sampled files, whether step 1 left every run-1 file
unchanged, whether 08 said PASS, the run-2 vs run-1 agreement figures from
`courses/<course>/runs/run2/run_comparison.md`, and every point where you had to choose something
`plan.md` does not fix.
