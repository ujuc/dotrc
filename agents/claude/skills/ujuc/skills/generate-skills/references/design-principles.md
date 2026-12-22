# Skill design principles

Local defaults. What to cut and where each fact lives follow
[skill-diet](../../../../skill-diet/skills/skill-diet/SKILL.md).

## Degrees of freedom

| Freedom | Instruction style | Best for |
| --- | --- | --- |
| Low | "Use this exact format" | Format-critical, high-repetition tasks |
| Medium | "Follow this structure, adapt as needed" | Patterns with context variance |
| High | "Use your best judgment" | Creative or highly variable work |

Default up, not down: start at the highest freedom the task tolerates and lower
it only for a fragility you can name. State the goal and constraints; leave the
route to the model. A recipe for an output's shape is a separate form, picked from
a [baseline failure](guidance-testing.md#match-the-form-to-the-failure). (Local
default. Model-specific finding for Fable: prescribing the route step by step
tends to hinder it; Claude Code model-config: *"Describe the outcome, not the
steps"*.)

A multi-workflow skill keeps `SKILL.md` a router: enough to pick the workflow
and find its reference or script, with each reference linked under its case
("`a.md` for migrations, `b.md` for rollout review"), never a blanket preload.


## Flowcharts

Add one only for a non-obvious decision or a loop an agent may leave early; use
lists for steps and tables for reference. Write it inline as a `mermaid` block,
which needs no install and renders on GitHub. For a picture meant for people,
draw it outside the skill and link the file. (Adapted from Superpowers
`writing-skills`.)

## Gotchas

Add a Gotchas section when the skill has failure points the model really hits,
each stated with the correct approach. Add an entry when a failure recurs or
one occurrence is severe, not after every stumble.

## Setup and state

- A skill that needs user-specific setup checks for a `config.json` (in the
  skill directory or `${CLAUDE_PLUGIN_DATA}`) and asks when it is missing.
- Store only approved, non-secret preferences, and only in an authorized state
  location.
- Persist run data (append-only log, JSON, SQLite) under `${CLAUDE_PLUGIN_DATA}`,
  which survives upgrades; the skill directory may not. Without that variable,
  use an explicitly authorized host location. Never invent a plugin variable or
  write another project's runtime data into global skill sources.

## On-demand hooks

Frontmatter `hooks` register when the skill is invoked and stay for the session.
Use them for guardrails too noisy to keep on always: block `rm -rf`, `DROP TABLE`
or force-push while touching prod, or block edits outside one directory while
debugging.

## Completion criteria and decision boundaries

- Say what "done" means up front. If done includes running, inspecting and
  fixing the result, write that in; a "stop for review after the first
  implementation" step pulls the model toward an early stop.
- Check the finished work once against those criteria with a named check (a
  command, a rubric). A review step after every stage and a "double-check" line
  add cost without catching more.
- A repair loop hands back the specific check that failed, has a round limit,
  and stops for a person when the limit is reached; the Claude Code team uses
  three rounds.
- State the limits the skill really has (rounds, experiments, minutes), sized
  for the task, and whether to finish fast or use what is available. An
  undersized or invented limit makes the model wrap up early.
- Calibrate permission wording to real risk: grant safe automation explicitly
  ("local tests use disposable fixtures; run them, fix failures and rerun without
  asking"), and reserve "never without approval" for destructive or out-of-scope
  actions.
- Strong run-to-completion wording lowers the chance the model asks about a
  genuinely ambiguous request (model-specific finding, Prompting Claude Fable
  5.1); keep explicit stop conditions where ambiguity is costly.

The check, loop and limit bullets are upstream recommendations from
[Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)
(its cost figures come from a toy support-desk benchmark) and
[How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/);
last checked 2026-12-09.
