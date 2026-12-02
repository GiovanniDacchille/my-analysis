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
├── coverage.md      the only allowed coverage rules and how to apply them
├── config.json      design defaults shared by every course
├── run_all.py       runs the steps in order, one course at a time
├── src/             the code, numbered in the order it runs
├── courses/         one folder per course
│   └── data100/
│       ├── course.json   the course block: name, raw folder, slides, exams, format
│       ├── README.md     what every data file is, its markers, known problems, ontology
│       ├── raw/          the dataset exactly as given; NEVER edited
│       ├── derived/      everything the code makes from the raw data
│       ├── hand/         my hand labels and coverage judgements
│       ├── results/      every table and figure, each made by one script
│       └── runs/         run 2 and full-run attempts, progress, samples, comparisons
├── logs/            session exports and the list of agent choices
├── mistakes.md      where the agent went wrong, and how it was found out
└── .opencode/       agents (card-writer, labeller, examiner, runner, coordinator), skills (label-items, judge-coverage, run-pipeline, run-pipeline-full, checking-results), commands (/label, /examine, /run-pipeline)
```

Read `courses/<course>/README.md` before working with any data file. Sub-agents follow their own file in `.opencode/agents/` instead, and read only what it allows. Use labels only as defined in `codebook.md`.

## Rules

1. Never modify anything in courses/<course>/raw/.
2. After every filter, merge or drop, print the number of rows and the reason.
3. Every number in a write-up comes from a file in courses/<course>/results/; name the script that made it.
4. Follow plan.md. Ask before changing anything in it, and list every analysis choice you make.
5. Fix random seeds, and log the prompt, output and model name of every model call.
6. No causal claims unless the design supports them. Say "I am not sure" when you are not.
7. If a tool or permission denies an action, report it and stop; never work around it
   (another tool, another agent, a copy).
8. Never write into courses/<course>/derived/label_batches/ or courses/<course>/derived/label_tests/ (inputs).
9. Never edit logs/ or mistakes.md unless I ask; propose the text instead.
10. Never start a sub-agent run (card-writer, labeller, examiner) or edit its output
    on your own; only the runs I type. Labeller and examiner runs go through /label
    and /examine in a runner session. The exceptions are the coordinator sessions I
    start with /run-pipeline: a run 2 session sends the labeller and examiner one
    batch per call and writes their output under courses/<course>/runs/run2/ only; a
    full session (/run-pipeline full) sends the card writer one lecture per call and
    the labeller and examiner one batch per call, and writes only
    courses/<course>/course.json during setup and files under
    courses/<course>/runs/full/.
