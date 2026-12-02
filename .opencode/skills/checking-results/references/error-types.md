# Error types (from `mistakes.md`)

`mistakes.md` has one "Error type" column and uses five values. This file says what each
one means here, so a failure you log in `courses/<course>/runs/run2/progress.md` uses the same words. You never edit
`mistakes.md`; you propose the row to me (AGENTS.md rule 9).

| Type | What it means | How it shows up in run 2 |
|---|---|---|
| **Wrong method** | the check or the script answered a different question than the one asked, or measured the wrong thing | a script counts headers as items; a check compares the wrong column; a sub-agent reports one level but writes another; a hard check reads the header but not the order |
| **Overclaiming** | the text says more than the evidence supports | a report says "identical" when only the row count matched; a comparison says "no differences" when it only checked one field; a script says PASS without doing the check |
| **Data changed without telling you** | an input moved, and the output moved with it, silently | a run-1 file modified during step 1; a run-2 sub-agent writing into `courses/<course>/derived/`; a sample input different from the batch it was copied from; a hand file edited |
| **Design** | the plan itself is wrong, not the code | a stage whose output cannot be produced under the plan's own permissions; two stages that need the same file in different states; a bar that cannot fail |
| **Process** | the right work done in the wrong order, or a rule skipped | a stage run before the previous one was checked; `checking-results` loaded after the next stage started; step 0 skipped; a failure fixed instead of reported |

When a failure fits two types, pick the one that says what went wrong first, and say the
other one in the detail column.
