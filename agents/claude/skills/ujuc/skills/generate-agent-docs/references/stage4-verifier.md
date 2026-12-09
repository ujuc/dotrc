# Stage 4 — Evidence-Based Verification

The short route in update-mode.md runs only the final artifact check and
reports PARTIAL. Elsewhere one read-only checklist verifier reviews the run. Use
SKILL.md's Session capabilities; unavailable independent execution must be
reported. The orchestrator alone applies authorized fixes.

## Phase 1 — Checklist verifier

Dispatch `references/roles/verifier.md` as read-only `Explore` at Advanced
routing, in a fresh context: "Read `<abs>/references/roles/verifier.md` first
and follow it." followed by the six inputs that file lists, every placeholder
resolved. A missing baseline, approval record or fact source makes its
dependent check UNVERIFIED, never PASS.

The role owns the ten-item checklist and the `VERIFICATION REPORT` format. A
required FAIL or UNVERIFIED prevents overall PASS; SKIP is only for an
inapplicable check, with a reason.

Without delegation the orchestrator runs the same checklist itself and reports
PARTIAL: self-review is not independence. Never claim the verifier ran when it
was unavailable. A finding class the verifier misses is added to its role
file; no second reviewer is stacked on it.

## Phase 2 — Bounded repair

Fix only grounded findings within authorized scope. A repair requiring new
files, policy changes or deletion outside authorization returns to scope
resolution. Preserve unrelated content. An observation from checks 4, 7 or 9
on a baseline line goes into the report as optional pruning; it is not
repaired.

Run the checklist at most three times (initial plus two repairs). If a required
FAIL/UNVERIFIED remains, consult an available advisor once if useful, then
report incomplete verification; do not claim completion or start a fourth loop.

## Final artifact check

For every write the verifier's last pass did not see (the short route's whole
patch, or an edit made after that pass), check each changed reference,
role-placement rule, preserved clause and affected checklist criterion against
the resulting files: a bounded check of that patch, not another reviewer loop.
Neither a file restriction nor a shared rule in a
CLAUDE.md with no imported AGENTS.md is a role-placement defect. Newly
broken references or unresolved required evidence
block PASS.

Report actual paths, changes, source fallbacks, checklist status and
final-check result. Overall PASS requires the dispatched verifier's required
checks to pass on the final bytes. Persistent defects are FAIL/incomplete. Never
describe PARTIAL or FAIL/incomplete as fully verified.
