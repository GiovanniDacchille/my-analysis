# Standing Instructions

## Purpose
This repository is a reproducible analysis project. An agent (or human) works
here to answer the question in `plan.md`. These instructions apply to every
session, and every agent must follow them.

## Layout
```
my-analysis/
├── AGENTS.md        standing instructions for the agent
├── plan.md          the question, the theory, and the test to run
├── codebook.md      the only allowed labels and how to apply them
├── data/README.md   what every data file is, its markers, known problems, ontology
├── data/raw/        the dataset exactly as given; NEVER edited
├── data/derived/    everything the code makes from the raw data
├── src/             the code, numbered in the order it runs
├── results/         every table and figure, each made by one script
├── runs/            run 2: the sample's inputs, the model outputs, the comparison
├── progress.md      run 2's log: one line per stage, then every choice plan.md does not fix
├── logs/            session exports and the list of agent choices
├── mistakes.md      where the agent went wrong, and how it was found out
└── .opencode/       agents (card-writer, labeller, examiner, runner, coordinator), skills (label-items, judge-coverage, run-pipeline, checking-results), commands (/label, /examine, /run-pipeline)
```

Read `data/README.md` before working with any data file. Sub-agents follow their own file in `.opencode/agents/` instead, and read only what it allows. Use labels only as defined in `codebook.md`.

## Rules

1. Never modify anything in data/raw/.
2. After every filter, merge or drop, print the number of rows and the reason.
3. Every number in a write-up comes from a file in results/; name the script that made it.
4. Follow plan.md. Ask before changing anything in it, and list every analysis choice you make.
5. Fix random seeds, and log the prompt, output and model name of every model call.
6. No causal claims unless the design supports them. Say "I am not sure" when you are not.
7. If a tool or permission denies an action, report it and stop; never work around it
   (another tool, another agent, a copy).
8. Never write into data/derived/label_batches/ or data/derived/label_tests/ (inputs).
9. Never edit logs/ or mistakes.md unless I ask; propose the text instead.
10. Never start a sub-agent run (card-writer, labeller, examiner) or edit its output
    on your own; only the runs I type. Labeller and examiner runs go through /label
    and /examine in a runner session. The one exception is a run 2 session I start
    with /run-pipeline: that session's coordinator sends the labeller and examiner one
    batch per call and writes their output under runs/run2/ only.
