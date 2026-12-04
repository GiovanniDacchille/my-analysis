# Reflection

Besides the error types given in the course, I identified two other types of errors that, although not relevant strictly speaking for the agents' work itself, were relevant for the overall completion of the project:

- **Design**: an error resulting from me or my AI assistant (Claude Opus 5.5) in the planning of the overall workflow at high level, or of the architecture to implement the workflow at a much lower level.
- **Process**: essentially an error in the sequential execution of the planned workflow (a step or a rule skipped, without wrong data).

An important point is that the AI assistant also makes mistakes, and its work therefore needs to be checked and questioned: a simple brainstorming may lead it to recognise one of its mistakes. These errors are extremely relevant when the pipeline becomes larger and larger. There I observed a shift in the share of errors, between the agents on one side and me and my assistant on the other, going from the former to the latter group (in `mistakes.md`, 13 rows involve the assistant and 6 involve me).

Often times the agents seemed to ignore rules and operate on matters that were not theirs. The way I solved this, when possible, was by limiting the agents' tools (for example, a runner agent with no tools at all).

Some errors, like the agent copying wrong IDs, couldn't be fixed with further instructions, since the error stems from the model not always being able to correctly carry out an instructed task: sometimes at random, sometimes in the same way every time on the same input, so that a rerun doesn't fix it either. These kinds of errors need a correction in the design, to perform the task more safely, or a check envisaging an eventual recomputation.

A check, though, only stops an error from spreading; only a change in the design stops it from coming back. The card writer left commas unquoted on Data 100 (#14): a check was added and it caught them, but on the second course the card writer did it again (#48), until the rule itself was changed (always quote). The same happened with the examiner citing a card outside the item's 15: in run 1 (#29), in run 3 (#51) and even with the larger model (#52).

Also, two checks that share an assumption fail together. The merge script and my assistant's card check read the files with the same kind of CSV reader, and both missed the same 8 broken rows (#15). It was my hand labelling, a check of a different kind, that found them.

One procedure that turned out to be really important was keeping records of the next steps (`plan.md`) or of the ones already computed (a log). This helps both the human to work at long intervals without slips, and the AI assistant to be consistent in its context even after compaction.

Especially due to Overclaiming errors, it is better to always check the output of the agent against the output files and the records.
