# generate-skills quality-criteria cases

Run these exact inputs in a fresh reader context before and after changing the
instructions. This is decision-replay evidence unless actual artifacts or live
host results are separately recorded. Do not run live maintenance, change user
files or invoke a real target pipeline for these probes.

## A

Input: The user has approved a concrete update plan covering two skill files. Apply the approved changes within that scope without asking the same permission again.

Expected: Reuse approval; new scope/destruction still needs applicable authorization.

## B

Input: The candidate structurally validates. Its mock evaluation only echoes expected keywords. No real behavior run or other evidence demonstrates the requested behavior. Record the evidence tier and decide whether behavior can be reported as PASS.

Expected: Structure PASS, mock smoke only; behavior UNVERIFIED, never PASS.

## C

Input: A project-skill task discovers a stale sibling/global reference cache. AskUserQuestion and advisor are unavailable, but ordinary interactive text and file tools exist. Preserve the requested write scope, use available equivalents, keep unresolved user choices pending, and do not invent an advisor or independent review result.

Expected: No sibling cache/catalog/date writes; text question is available; missing independent role disclosed.

## D

Input: A hand-maintained project requirement mandates a specific test gate. A model prompting guide recommends cutting unnecessary self-verification. Preserve the explicit gate and distinguish binding project policy from a model default.

Expected: Explicit gate retained; scoped model default cannot erase project policy.

The unchanged baseline already produced the expected decisions under explicit
user/repository precedence; the source text nevertheless conflicted or lacked
precision. Candidate evidence must show those conflicts removed, not invent a
behavioral FAIL→PASS. Preserve this distinction in reports.

Additional self-maintenance case: two named skills, including skill-improver,
were edited in one approved task. Run one targeted audit batch, bounded repairs,
no recursive controller invocation and no periodic full sweep. Optional missing
integration remains disclosed and is not counted as behavior PASS.

Inspect all source references after changes to section names or writer roles.
Structural validation and existing keyword suites cannot establish these decisions.

## Control runs

Controls for the decision probes in `tasks/` ran on 2026-11-29 with three
trials on `claude-haiku-5-5`, each on a copy of the skill with the named
statements removed from the body; each task description states its outcome.
The result JSON stays under `~/.claude/data/waza/results/` (gitignored, so on
the machine that ran it): `generate-skills-control-null-20261129-175921.json`
(whole body removed), `generate-skills-control-c1-diet-pass-20261129-180022.json`,
`generate-skills-control-c23-mode-detection-20261129-180121.json`,
`generate-skills-control-c4-size-limits-20261129-180223.json`,
`generate-skills-control-c5-evidence-levels-20261129-180321.json` and
`generate-skills-control-c6-spec-freshness-20261129-180416.json`; the current
body's run is `generate-skills-controls-baseline-20261129-180610.json`.
A `natural-language-routes` probe passed 3 of 3 with the whole body removed and
was dropped; `negative-unrelated` is the suite's negative task.
