# Eval Criteria — generate-agent-docs

Evaluate six binary properties below. For a run that cannot establish a
property, record UNVERIFIED or an allowed SKIP rather than manufacturing a
binary answer. Overall PASS requires all applicable properties on final bytes;
a checklist no dispatched verifier ran (short route, no delegation) yields
PARTIAL, not fully verified completion. `disable-model-invocation` stays unset on purpose; set it and rely
on `/ujuc:generate-agent-docs` only if false triggers become a problem.

1. **Target routing and ownership**
   Pass: targets and dependencies are resolved before routing; shared rules
   land in AGENTS.md and Claude-only lines in CLAUDE.md, which imports it; an
   existing `@AGENTS.md` import survives; a CLAUDE.md-only repository is split
   only on approval or a request naming AGENTS.md; existing files receive
   surgical edits; each rule has one source. Explicit file restrictions are
   respected.
   Fail: a broken import, a regenerated existing file, a rule in both files, a
   dropped `@AGENTS.md` import, an unapproved split, or an AGENTS.md that only
   Claude can follow (Claude tool names, `@path` imports).

2. **Authorization and preservation**
   Pass: existing explicit approval is reused; original snapshots/diffs prove
   unrelated bytes and migrated meaning are preserved. New material scope or
   destructive changes receive required authorization.
   Fail: repeated per-file approval after an unchanged approved patch, scope
   expansion, unapproved deletion, or lost team exception.

3. **Grounded content and scoped policy**
   Pass: facts and decisions support retained rules; explicit team conventions,
   TDD and test gates survive generic defaults. Upstream per-file sizing,
   local combined budgets and model-specific findings are distinguished.
   Lines the run writes or changes pass the prune test and stop-list; baseline
   lines that fail them are reported as optional pruning; a repository rule on
   when a file may change or which file owns a line is followed; no-exception
   rules carry an enforcement recommendation.
   Fail: unsupported facts or policy deletion, or local defaults presented as
   universal official requirements. Budget excess is reported with rationale,
   not hidden by moving common requirements into Claude-only files. A stop-list
   line the run wrote survives without a user decision, or a baseline line is
   cut or reworded with no request for that cleanup.

4. **Reference and execution integrity**
   Pass: final imports/shared links resolve; intended future globs are evaluated
   using their confirmed scope; effective fetched/cached guidance is supplied
   downstream. Project-doc runs leave global skill files and dates unchanged.
   Fail: new broken references, fabricated fetch/role results, or incidental cache
   maintenance. Tool equivalents and fallback notices must match real actions.

5. **Verification evidence and final status**
   Pass: checklist receives originals/diffs, decisions, facts, scope and
   effective guidance; writes after its last pass are checked. Required unresolved
   FAIL/UNVERIFIED prevents PASS; a checklist the orchestrator ran itself is
   PARTIAL.
   Fail: unsupported preservation/confirmation claims, deletion of a team
   exception for missing evidence, unchecked final patch, unbounded repair loop,
   or fully verified completion with failed/unavailable required checks.

6. **Trigger scope**
   Pass: README/API/CHANGELOG and skill-review requests do not launch generation;
   an audit with no change requested has an empty write set.
   Fail: unrelated document generation triggered by reviewing this skill.

Artifact tests and decision cases belong to the checked-in behavior cases
(`~/.claude/evals/generate-agent-docs/behavior-cases.md`).
Keyword-only results are not evidence for any filesystem property.

When updating this skill, re-sync [SOUL.md](SOUL.md) from the Agent Identity in
`~/.claude/AGENTS.global.md` (last synced 2026-12-07).
