# Eval guide for skills

## Binary criteria

Write 3–6 yes/no checks, under `## Eval Criteria` at the bottom of `SKILL.md` or
in a root `evals.md` (autoresearch reads both). Fewer misses coverage; more makes
the skill optimize for the eval surface.

```
EVAL [number]: [Short name]
Question: [Yes/no question about the output]
Pass condition: [What "yes" looks like — be specific]
Fail condition: [What triggers a "no"]
```

- Two reviewers must reach the same answer alone ("Does every file path in the
  output exist on disk?", not "How accurate is it?").
- Grade the output, not the effort ("contains data from the file", not "read the file").
- Not so narrow the skill can game it: "fewer than 200 words" buys brevity at any cost.
- If one check always passes with another, drop one. If every check passes on a
  bad output, the checks are wrong.
- Report each result with the statuses in [evidence levels](../SKILL.md#evidence-levels).

A diet eval follows
[skill-diet's eval](../../../../skill-diet/skills/skill-diet/references/eval.md).
A new skill uses the no-guidance transcript as its baseline, since no runnable skill exists yet.
