# Update Mode: U1–U3

U1 follows Stage 1, U2 runs during Stage 2, U3 replaces Stage 3 for existing
files, and the Stage 4 roles follow all writes outside the short route. Any
existing file is a baseline, regardless of its author or origin. The one
exception is a CLAUDE.md that `/init` wrote earlier in this run
([init first](../SKILL.md#route-by-file-state)): it is the run's own draft, so
prune and split it by the new-file rules without separate approval.

## U1 — Audit selected targets

1. Keep the original contents of every selected existing file in the
   conversation for preservation checks, never as a copy on disk. Diff with
   `git diff` for tracked files; otherwise Read the file again and compare it
   with the kept original. Record absent files and unresolved imports.
2. Inventory headings, sizes (lines, and bytes for AGENTS.md), imports
   (including `@AGENTS.md`) and supporting references. Inspect dependencies,
   AGENTS.md included, read-only when unselected. Record any rule, in the
   selected files or the instruction files that apply above them, on when a
   file may change or which file owns a kind of line: that is the
   repository's change policy for U2.
3. Detect a rule-bearing AGENTS.md that no CLAUDE.md imports, a CLAUDE.md-only
   layout (propose the split once; a CLAUDE.md importing a shared instruction
   file under another name is not one), a rule duplicated across AGENTS.md and
   CLAUDE.md, a shared rule in CLAUDE.md or a Claude-only line in AGENTS.md,
   an `@path` import or `AGENTS.override.md`/`AGENTS.local.md` that forks
   what agents read, stale facts with repository evidence, broken references,
   and pre-direct-read workarounds (a prose "read AGENTS.md" line or a
   SessionStart hook printing it; claude-code-best-practices.md AGENTS.md
   section). A `CLAUDE.local.md` with no CLAUDE.md or `.claude/CLAUDE.md` at
   or above the target stops Claude reading AGENTS.md: name that cause.
4. Present a compact table: path, exists/missing, role, proposed change,
   evidence. Unfamiliar structure is not proof of drift.

Never delete an exception or team
requirement merely because it is discoverable or exceeds a default budget.

## U2 — Compare and resolve scope

Compare current repository facts, applicable project instructions and user
decisions with the audit. Separate evidence-backed corrections from optional
pruning. Use the policy precedence and local budgets in
claude-code-best-practices.md, and the exceptions in model-prompting-guides.md,
context-engineering-claude5.md and tdd-agent-loop.md.

A baseline line whose only defect is a pruning default, a stop-list row or a
model finding (`[W]`, C1–C4, T1, the prune test) is optional pruning. List it
with the rule it meets and that rule's source, a model guide (`[W]`, C1–C4,
T1) or a general default (the prune test, a budget), and patch it
only when the user selects it or the request asks for that cleanup: a request
to update or refresh a file authorizes the corrections its facts need, not
this pruning. Where the recorded change policy protects the line, say so and
mark it report-only. A line the policy assigns to another file goes there under
the policy's conditions; report an unmet condition (no observed failure, for
example) instead of writing the line.

On the report-only route, when no change policy is recorded, the report may
end with the single line [change-reasons.md](change-reasons.md) describes.

Report: path, original text, proposed text, reason, source, authorization
status. Check that:

- every new line lands in its owner (stage3-generator.md ownership): a shared
  rule in AGENTS.md (CLAUDE.md when it does not import AGENTS.md), a
  Claude-only line in CLAUDE.md, a path-scoped Claude rule in
  `.claude/rules/`; an existing `@AGENTS.md` import stays;
- links and nested imports resolve relative to their files;
- path-scoped rules use paths where relevant (a glob without current matches is
  a review observation, not proof a deliberate future rule is invalid).

Reuse explicit authorization already in the conversation: "apply all listed
edits" approves those exact edits once; do not ask per file. Ask only for a
material unresolved choice, newly expanded scope, a destructive operation, or
an explicit repository approval requirement, and resolve it before dependent
writes. Preserve unselected or unapproved content and report observations
separately.

Splitting a CLAUDE.md-only repository, moving a rule between AGENTS.md and
CLAUDE.md, or folding AGENTS.md into CLAUDE.md is a structural proposal that
needs approval (a request naming AGENTS.md approves the split), not an
authorized edit.

Preserve existing team TDD, nondefault conventions, safety rules and test gates
unless the user requests their change. Prior explicit decisions count as
confirmation; do not force a fresh interview for the same decision.

## U3 — Apply authorized patches

Write in dependency order:

1. Selected contributing-docs/ files.
2. Selected root or nested AGENTS.md files.
3. Selected root or nested CLAUDE.md files.
4. Selected .claude/rules/ files.

Edit surgically. For each patch, keep before/after content and authorized scope
in the conversation, not in a backup file. Preserve all unrelated bytes. If a needed destination is outside explicit
scope, present that dependency before altering either file.

Create missing authorized files with Stage 3 rules; never regenerate existing
ones. Deletion requires explicit authorization. A fix suggested during review
has the same scope and preservation requirements as the original patch.

## Short route

Use it when the user supplies the facts and AGENTS.md or CLAUDE.md exists;
otherwise take the normal path. Stage 0 still runs. A request that merely
names CLAUDE.md still places a shared fact in an imported AGENTS.md.

1. Run U1 steps 1 and 3 on the owning files only, and read the instruction
   files that apply above them for a change policy.
2. Place each fact:

   | Fact | Destination |
   | --- | --- |
   | Project rule for every agent | AGENTS.md when CLAUDE.md imports it or no CLAUDE.md exists; else CLAUDE.md, with the split or import proposed in the report |
   | Claude Code–only rule | CLAUDE.md (a new one beside AGENTS.md starts with `@AGENTS.md`, and the report names nested AGENTS.md files it hides), or an existing `.claude/rules/` file when path-scoped |
   | Already stated in AGENTS.md or CLAUDE.md | No write; say where it already is |
   | A kind of line the repository's change policy assigns to a named file | That file, under the policy's conditions; report an unmet condition instead of writing |
   | Personal | No write, not even a new `CLAUDE.local.md` or `.gitignore` entry; name the user-global file of each harness the user runs (agents-md-best-practices.md table), or `CLAUDE.local.md` when a CLAUDE.md exists |
   | From session corrections: one-off or discoverable | Drop and say why |
   | Dictated with "add this" | Keep under policy precedence, in the owner above or a restricted file (`CLAUDE.md만`, `AGENTS.md만`); only a named file overrides Personal. If it would push the project AGENTS.md chain past Codex's 32 KiB, follow stage3-generator.md's budget rule instead of writing it as is |

3. Run U2 and U3 on the placed facts only: add no other line the user did
   not supply except the `@AGENTS.md` import a new CLAUDE.md needs, and report
   U1 findings without patching them. Then run stage4-verifier.md's
   final artifact check. Report PARTIAL.
