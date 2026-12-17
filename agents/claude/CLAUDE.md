@AGENTS.global.md

# Claude Code

## Delegation

- Use `Explore` for discovery that spans many files when only the conclusion matters; read a few known files directly.
- With ultracode on, run workflows as it directs and include an independent verification pass; state the token budget before each run. With it off, reserve `Workflow` for large evals, compliance checks, cross-verification, or bulk triage, and test a narrow slice first.

## Skills

- Personal skills are namespaced `ujuc:<name>`; the upstream plugins use `skill-diet:<name>` and `egm:<name>`, and every other skill directly under `~/.claude/skills/` is bare. When a project skill under `.claude/skills/` covers the same request, use the project skill.
- When a request matches an available skill, invoke it with the `Skill` tool before acting.
- When a skill names a tool this session lacks, use a local equivalent; if none exists, skip that step and report it.

## Writing

- Before handing over or seeking approval for Korean prose written for human readers, run the `ujuc:humanizer` skill in fast mode when the proactive-use clause in its `description` applies; that clause is the only copy of the target, length, and exclusion rules.
