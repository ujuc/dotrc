## Work Rules

- Commit scopes: `skills` for `claude/skills/` and `claude/evals/`, otherwise `agents`.
- Personal skills live under `claude/skills/ujuc/skills/<name>/` and load as the `ujuc@skills-dir` plugin, so each is invoked as `/ujuc:<name>`; `dual-brain` (git subtree) and every untracked skill installed directly under `claude/skills/` (such as `ego-browser`, `archify`) are bare; the upstream plugins `skill-diet` (git subtree) and `egm` (release asset) load as `<name>@skills-dir` and are invoked as `/skill-diet:skill-diet` or `/egm:<skill>`.
- After changing `agents/claude/skills/ujuc/skills/<name>/`, run `bash agents/claude/skills/ujuc/skills/generate-skills/scripts/validate-skill agents/claude/skills/ujuc/skills/<name>` from the repository root, then run `skill-improver`.
- For suites under `agents/claude/evals/<skill>/`, run `bash agents/claude/skills/ujuc/skills/waza/scripts/waza-run.sh eval <skill>` (the `waza` skill); never invoke the `waza` CLI directly.

## Configuration Boundaries

- Keep runtime state and secrets outside tracked files.
- `claude/settings.json` is ignored since 2026-10-18 because `/config` and plugins rewrite it; never `git add` it. The copy to paste on a new machine is the root `README.md` `settings.json` section: update that block when hooks, permissions, env, or `pluginConfigs` change.
- `claude/` is symlinked to `~/.claude`; files inside it must not reference outside the tree with relative paths.
- `claude/` mixes tracked configuration with ignored runtime state. Follow `.gitignore`; write ignored state only when a checked-in hook or workflow owns that path.
- Treat `claude/plugins/` as read-only.
- Add `.gitignore` entries when tools create new runtime files under `claude/`.
- `claude/mcp.json` is empty by default; configure MCP through the Claude Code UI, which writes to `~/.claude.json`.
- `claude/AGENTS.global.md` holds the shared user-global rules for every harness (Agent Identity synced with `claude/SOUL.md`); `claude/CLAUDE.md` imports it and adds Claude-only rules. Keep the combined size under 200 lines and the shared file under Codex's 32 KiB cap.
- Global instructions are split into four layers. Each layer has one reason to change, and a commit changes one layer unless it moves lines between layers:
  - Roots: `claude/SOUL.md` and its English mirror, the Agent Identity in `claude/AGENTS.global.md`. Change them only when the user redefines who the agent is.
  - User decisions: the rest of `claude/AGENTS.global.md`, shared by every harness. Each line is a fact about the user or follows from the roots. Change it only when the user decides to; a model release is not a reason.
  - Model prescriptions: `claude/rules/model-prescriptions.md`, loaded only by Claude Code: rules a specific model needed because it did not follow the roots on its own. Add a line only after an observed failure, and name the root, the model and what happened in the commit body. When the default model changes, empty the file and restore only the lines whose failure recurs.
  - Tooling facts: `claude/CLAUDE.md` and `claude/rules/skill-routing.md`, which hold what only Claude Code can use (skill invocation, subagent types, hooks). Change them when the tooling changes.
- Repository-root `.claude/<type>/` is project-local; `agents/claude/<type>/` is user-global. Put reusable skills under `agents/claude/`.

## Ask First

- Modifying `claude/settings.json` or `claude/mcp.json`.
- Adding a top-level directory under `agents/` (may require dotrc symlinks) or changing `claude/SOUL.md` (its Agent Identity syncs into `claude/AGENTS.global.md`).
