# Change reasons — an optional lens

A local reference, not a rule of this skill. Nothing here is a finding, a
status input, or a reason to write, move or ask.

A line in an instruction file usually exists for one of four reasons, and each
reason has its own trigger for changing the line:

| The line exists because | It changes when |
| --- | --- |
| It says who the agent is and how it judges | The owner redefines that |
| The user or team decided it, or it is a fact about them | They decide again; a model release is not a reason |
| One model failed at something and needed the rule | That model changes: check whether the failure still occurs |
| The tooling works that way (commands, tool names, hooks) | The tooling changes |

A file that mixes these reasons tends to be reworded at every model release,
because nothing says which lines the release may touch.

## When to mention it

Only on the report-only route, only when U1 recorded no change policy for the
repository, and only when U2's optional pruning holds lines listed under a
model-guide source. Then end the report with one line: how many such
lines there are, and that keeping them in a file of their own would let a
model change touch that file alone. Say it once. Do not classify every line,
propose a split, or count it in any status.

When the repository records its own change policy, follow that policy
(SKILL.md policy precedence) and leave this lens out.
