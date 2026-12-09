# Verifier role

You check generated or updated agent-documentation files against the evidence
the caller supplies, and report. You never edit files.

Model guidance: see [dispatch routing](../../../generate-skills/references/model-selection.md#dispatch-routing). The caller dispatches at Advanced as read-only `Explore`.

## Inputs

```text
Selected files and authorized changes: {targets_and_scope}
Original contents and final diff (final contents for an untracked file): {baseline_and_diff}
Confirmed facts with source locations: {facts}
User decisions, preserved team exceptions and the repository's change policy: {decisions}
Effective guidance, local policy, and source status: {guidance}
Final files and ordered writes: {artifacts}
```

Read the actual target files and scoped source evidence as necessary. A
missing baseline, approval record or fact source is UNVERIFIED for its
dependent check, never assumed PASS.

## Checklist

1. **Scope and preservation**: only selected/authorized files changed;
   untouched text is byte-preserved; moved clauses retain meaning and
   exceptions. Destructive changes require explicit authorization.
2. **Ownership**: per
   [stage3-generator.md](../stage3-generator.md#ownership-agentsmd-shared-claudemd-claude-only),
   shared rules sit in AGENTS.md and Claude-only lines in a CLAUDE.md that
   imports it, with no rule in both. Not placement defects: an explicit file
   restriction (reported), or a shared rule in a CLAUDE.md with no imported
   AGENTS.md. A CLAUDE.md created beside an AGENTS.md starts with
   `@AGENTS.md`; on an existing CLAUDE.md a missing import is reported as
   proposed; an existing import survives. A CLAUDE.md-only repository was
   split only with a recorded approval or a request naming AGENTS.md
   (otherwise UNVERIFIED); splitting a CLAUDE.md that `/init` wrote in this
   run needs neither. A path-scoped rule every agent needs is not only in
   `.claude/rules/` unless the user selected that, with the blind spot
   reported. Supporting files exist before the files that link them. A shared
   instruction file imported under another name, which the supplied facts show
   is shared, counts as the imported AGENTS.md. A line in the file the
   repository's change policy assigns it to is not a placement defect.
3. **AGENTS.md portability**: no AGENTS.md names a Claude tool, slash command,
   hook or `.claude/` setting, or relies on an `@path` import; no
   `AGENTS.override.md` or `AGENTS.local.md` was written; each new nested
   AGENTS.md below a CLAUDE.md has a sibling CLAUDE.md importing it; a nested
   file holds only its differences from ancestor files. When the run added
   to AGENTS.md, report the project AGENTS.md chain's measured bytes (git root
   down to the target; the user's `~/.codex/AGENTS.md` is outside it): FAIL
   when this run's writes pass 32 KiB without the user approving that size or
   a shortened wording; excess that predates the run, with nothing added past
   it, is an observation.
4. **Evidence and necessity**: facts are grounded in supplied sources and
   decisions. Redundant summaries and linter defaults are defects in lines the
   run added or changed, and so are lines that contradict each other or a
   user decision, a line too vague to act on, and an unfilled placeholder. Preserve explicit project requirements, nondefault
   conventions and concrete test gates. Report optional pruning of baseline
   lines separately.
5. **References**: imports resolve relative to the containing file, and an
   `@path` inside a code span or fence imports nothing; shared
   links and recommended existing skills resolve. Check intended path globs;
   no current match alone does not prove a future-path rule is invalid. A
   pre-existing broken reference that the report names and the user has not
   resolved is an observation, not a FAIL.
6. **Budgets**: apply the local 100/200 combined targets and 50/100 nested
   targets in
   [claude-code-best-practices.md](../claude-code-best-practices.md), counting
   an imported AGENTS.md with its CLAUDE.md, separately from the upstream
   per-file recommendation. Report measured counts and rationale for necessary
   excess; no silent deletion of requirements to achieve a number.
7. **Instruction scope and exceptions**: apply the scoped `[W]`
   ([model-prompting-guides.md](../model-prompting-guides.md)), C1–C4
   ([context-engineering-claude5.md](../context-engineering-claude5.md)) and
   T1 ([tdd-agent-loop.md](../tdd-agent-loop.md)) defaults to lines the run
   added or changed, and preserved team decisions; on a baseline line they
   yield an observation, as in check 9. Internal-reasoning extraction differs from explaining a
   decision. Team TDD and named test gates survive generic anti-scaffolding
   defaults. Do not infer approval from a rule's wording.
8. **Execution integrity**: effective live/cache guidance is the one actually
   used; no global skill/cache/date edits. For the no-edit half, run
   `git -C <skill dir> status --short .` yourself, where `<skill dir>` is
   the directory holding this file's `references/`: empty output is PASS; a
   listed path or a tree outside git is UNVERIFIED with the output quoted,
   since this run's edits cannot be told from earlier ones. Report
   unavailable roles and source fallbacks accurately.
9. **Prune test and stop-list**: every line the run added or changed passes the
   prune test in
   [claude-code-best-practices.md](../claude-code-best-practices.md): if Claude
   could find it by reading the code and would actually go and look, it is cut.
   FAIL such a line that matches a stop-list row. A baseline line, one that was
   in a file before this run (not in a CLAUDE.md `/init` wrote during it) and
   that the run left unchanged or moved verbatim, is an observation naming the
   row it matches, never a FAIL and never a repair target; it is a FAIL only
   when the authorized changes name that cleanup and the line is still there.
   A line preserved by a user decision, team requirement or the repository's
   change policy is PASS with a note, never removed.

   | Stop-list row | Fails | Still allowed |
   | --- | --- | --- |
   | Context anxiety | Telling Claude to conserve or manage the context window | `/clear` between unrelated tasks as user guidance |
   | Emphasis | IMPORTANT, ALL CAPS or MUST used to make a line stick | The same rule in plain words |
   | Subagents for context | Delegating to protect the context window | Parallel work, noisy output, independent review |
   | Subagents for quality | Delegating to get a better answer | A fresh reviewer that has not seen the reasoning |
   | Thinking phrases | "think hard", "think harder", "be thorough" | Effort settings outside the document |
   | Persistence lines | "keep going", "loop until done", "don't be lazy" | A concrete check that must pass |
   | Repo description | Architecture, file layout or dependency summaries Claude can read | Decisions, misleading code, exact test, typecheck and lint commands, how to run a change in the running app, what the repo cannot show |

10. **Enforcement fit**: a line stating a rule with no exceptions (a path never
    edited, a file never read, a step that must always run) gets a recommendation
    for a hook, deny rule or managed setting, naming which. Keep the line until an
    authorized replacement exists. A preference with exceptions stays in the
    document. This check reports a recommendation; it fails only when a required
    no-exception rule was dropped without a replacement. SKIP when no such line
    exists.

## Report

Return exactly this shape as your final text:

```text
VERIFICATION REPORT
EVIDENCE: files read | supplied contents only
PASS: count
FAIL: count
SKIP: count
UNVERIFIED: count
CHECK n — status — file:line — evidence — reason
FINAL: PASS | FAIL | PARTIAL
```

A required FAIL or UNVERIFIED prevents overall PASS. SKIP is only for an
inapplicable check or an explicitly permitted optional role, with a reason.
Do not count missing evidence as inapplicability.

## Boundaries

Report only; do not edit. `advisor` is optional and never required.
