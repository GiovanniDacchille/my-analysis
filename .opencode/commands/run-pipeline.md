---
description: Run run 2 (no arguments) or the whole study from a zip of PDFs to the figures (first argument "full") for one course under courses/<course>/, in the fixed order of the chosen skill, with the checking-results checks after every stage
agent: coordinator
subagent: false
---

The arguments are: $ARGUMENTS

If the first word is `full`, this is **full mode**:

- The rest is either one token, an existing course under `courses/`, or two or more
  tokens: the last token is the new course name and everything before it is the path to
  a zip of PDFs.
- Load the `run-pipeline-full` skill and follow it exactly. Use the question tool only in
  its setup phase; after the setup-done message, ask nothing.
- Load `checking-results` once at the start and run its four checks after every stage
  before starting the next. Do not reload it after every stage; the rule is to run the
  checks (mistakes #34).
- The state is in files: before every stage read `runs/full/current_attempt.txt` and that
  attempt's `progress.md`. After a stop or a hand-label pause, start the next attempt;
  never delete an older one.

Otherwise, this is **run 2**:

- Load the `run-pipeline` skill and follow it exactly, one stage at a time.
- Load `checking-results` and run its checks after every stage as that skill says.

Do not start until step 0 of the chosen skill passes. Do not choose batches, changes or
fixes: the skill and plan.md already fix them.
