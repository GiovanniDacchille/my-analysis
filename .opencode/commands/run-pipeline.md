---
description: Run run 2 alone for one course under courses/<course>/, in the fixed order of the run-pipeline skill, with checking-results after every stage
agent: coordinator
subagent: false
---

Run run 2 for the course folder named here (or the only folder under courses/). Load the run-pipeline skill and follow it exactly, one stage at a time, and
load the checking-results skill after every stage before starting the next. Do not start
until step 0 of the skill passes. Do not choose batches, changes or fixes: the skill and
plan.md already fix them.
