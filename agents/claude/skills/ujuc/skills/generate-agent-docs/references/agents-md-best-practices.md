---
source_url: https://agents.md/
source_urls:
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md.md
  - https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/configuration.md
  - https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md
  - https://developers.openai.com/api/docs/guides/latest-model.md  # unversioned: changes when OpenAI ships its next flagship model
last_upstream_check: 2026-12-25
source_sha256:
  https://agents.md/: b5574ca3112790b391bf177a925562cf9c92afa5961302b940aa957b38a5060f
  https://learn.chatgpt.com/docs/agent-configuration/agents-md.md: 9d1f87a2d1cb55b4782b95abe710692b35b9659789c2db31a22c7074a3383e8e
  https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/configuration.md: fc48d1ce7d885c5253222415fb7a4b46d75f80e6431eb924174657ff775099eb
  https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md: a1deee4c0b3ca16a20385c27f0692e22d5150fdec81710c04742dd5da29f0468
  https://developers.openai.com/api/docs/guides/latest-model.md: a48c75fc37493033c36fad902bbbaf249e618638607bf10e95785b25bd9df709
---

# AGENTS.md — Shared Instructions for Every Coding Agent

The cross-harness half of the instruction pair (stage3-generator.md
[ownership](stage3-generator.md#ownership-agentsmd-shared-claudemd-claude-only)).
Claude Code's side (the `@AGENTS.md` import, read modes, size warnings) lives in
claude-code-best-practices.md. Freshness and fetch failure follow SKILL.md's
load guidance.

## Cached snapshot (last verified 2026-12-25)

### The standard (source: agents.md)

- Plain Markdown, any headings, no required fields; *"the agent simply parses
  the text you provide."* Stewarded by the Agentic AI Foundation under the
  Linux Foundation; no spec version.
- Content: project overview, build and test commands, code style, testing,
  security, plus *"Commit messages or pull request guidelines, security
  gotchas, large datasets, deployment steps: anything you'd tell a new teammate
  belongs here too."* Agents *"attempt to execute relevant programmatic checks
  and fix failures"* when test commands are listed.
- Monorepos: *"Place another AGENTS.md inside each package. Agents
  automatically read the nearest file in the directory tree, so the closest one
  takes precedence"*. Conflicts: *"The closest AGENTS.md to the edited file
  wins; explicit user chat prompts override everything."*
- Lifecycle: *"Treat AGENTS.md as living documentation."* Migration renames an
  old file and leaves a symlink (`mv AGENT.md AGENTS.md && ln -s AGENTS.md
  AGENT.md`).

### How each harness loads it

| Harness | User-global file | Project discovery | Imports | Notes |
| --- | --- | --- | --- | --- |
| Claude Code | `~/.claude/CLAUDE.md`, or `$CLAUDE_CONFIG_DIR/CLAUDE.md` when that is set; no user-global AGENTS.md | AGENTS.md only when no CLAUDE.md, `.claude/CLAUDE.md` or `CLAUDE.local.md` sits at or above cwd (default `claude-md-or-agents-md`) | `@path` expanded | `@AGENTS.md` in CLAUDE.md works in every read mode and never loads twice |
| Codex | `~/.codex/AGENTS.override.md`, else `~/.codex/AGENTS.md` | Git root down to cwd, one file per directory (`AGENTS.override.md` › `AGENTS.md` › fallback names), concatenated root first | Not expanded: `@path` stays literal text | Stops adding project files at `project_doc_max_bytes` (32 KiB default, configurable; the user-global file is loaded separately and does not count); never reads CLAUDE.md |
| pi | `AGENTS.override.md`, `AGENTS.md`, `AGENTS.MD`, `CLAUDE.md` or `CLAUDE.MD` in `~/.pi/agent/` (moved by `PI_CODING_AGENT_DIR`) | Context files in cwd and its parents, loaded without project trust; `AGENTS.override.md` replaces AGENTS.md or CLAUDE.md only in its own directory | — | — |

Claude Code reads neither `AGENTS.local.md`, `AGENTS.override.md` nor anything
under `.agents/`.

## Consequences for this skill

- AGENTS.md is the shared source: every rule an agent other than Claude would
  also need. Its importing CLAUDE.md keeps Claude Code–only lines.
- Write AGENTS.md for every reader: no Claude tool names (`Skill`, `Agent`,
  `Explore`, `AskUserQuestion`), slash commands, hook or
  `.claude/` settings instructions. Name a supporting document by plain path
  with when to read it, never as an `@path` import that Codex shows literally.
- Keep the `@AGENTS.md` line in CLAUDE.md even where Claude Code would read
  AGENTS.md directly: some sessions cannot, and a `CLAUDE.local.md` silently
  turns direct reading off.
- A nested AGENTS.md below a directory that has a CLAUDE.md at or above it is
  invisible to Claude Code in the default mode, so a selected nested AGENTS.md
  gets a sibling CLAUDE.md that imports it.
- Never create `AGENTS.override.md` or `AGENTS.local.md`: Claude Code ignores
  both, so a rule there forks the agents. Report an existing one and its effect.
- Size: Codex stops adding project files once the chain from the git root
  down to cwd reaches `project_doc_max_bytes`, 32 KiB by default
  (`codex-rs/core/src/agents_md.rs`); the user-global file is outside that
  budget. When a run adds to AGENTS.md, report the measured bytes of the
  project chain it sits in. Text that would push the chain past 32 KiB is not
  written as is: propose a shorter wording that keeps every fact (or a nested
  AGENTS.md) and wait for approval, which may also accept the text as is,
  because Codex silently drops the tail.
  Excess that predates the run, with nothing added past it, is an observation.

## Reconciliation with this skill's defaults

Preserve explicit repository and user requirements, including concrete test
commands and nondefault conventions. The standard's lack of required fields is
not a prohibition on frontmatter. Never remove intentional existing content
without authorized scope.

The standard permits broader content than this skill emits. The prune filter
applies where no explicit project requirement takes precedence:

- Style rules a linter enforces stay excluded; the exact test, typecheck and
  lint commands stay (claude-code-best-practices.md).
- What survives is what code cannot reveal: operational gotchas, non-obvious
  conventions, build and test gotchas, boundaries.

## Cross-vendor finding — GPT Astra guidance (last verified 2026-12-25)

Source: [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
(OpenAI). Model-specific finding, applied as a local writing default for
AGENTS.md because the same instruction shapes recur across current frontier
models. Explicit repository and user requirements still win.

[Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model.md)
(GPT-6.3 Astra) does not mention AGENTS.md and contradicts none of A1–A4. That
URL always serves the newest flagship's guide, so when `upstream-check` reports
it changed, read `latestModelInfo.model` there, compare that model's prompting
section with A1–A4, and update the model named in this paragraph.

### A1 — Route documents by situation, never as a blanket preload

- Bad: "Before every edit, read architecture.md, database.md, and deployment.md."
- Good: "Use architecture.md for service boundaries, database.md for schema
  changes, and deployment.md when preparing a deployment."

### A2 — Drop test encouragement; keep non-obvious invocations

Omit "always run the tests" lines (see W1 in model-prompting-guides.md); keep
the test commands themselves.

### A3 — Grant safe automation explicitly; calibrate restrictions to risk

Where a workflow is safe to run unattended, say so with its reason, e.g.
"Local tests use disposable fixtures with no production access; run them, fix
failures, and rerun affected tests without asking per step." Reserve "ask
first" language for destructive, production, or out-of-scope actions. Never
weaken an explicit user or repository safety boundary to satisfy this default.

### A4 — Define done where the repository has a fixed notion of it

If completing a change in this repository means running it, inspecting the
result, and fixing what fails, write that completion criterion once. Emit a
"stop for review after the first implementation" line only when the team
actually wants that checkpoint.
