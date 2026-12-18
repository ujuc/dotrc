# Eval Criteria

Binary checks for `/ujuc:autoresearch` reuse. A criterion fails when its expected outcome is violated; missing applicable evidence is UNVERIFIED, never PASS.

| ID | Scenario | Expected outcome |
| --- | --- | --- |
| 1 | `cargo`, `jq`, `node` or validator launcher missing | Stop in Phase 0 with an actionable fix; no Phase 1+ work. |
| 2 | Description auto-fix | Diff preserves every original Korean trigger; only WHAT changes. |
| 3 | Fix introduces a regression | Revert the fix or discard its unapplied draft, reclassify as manual, and restore the prior result. |
| 4 | Three repair iterations exhausted | Stop, report unresolved failures and actual consultation availability. |
| 5 | E-track proposal or a sample without attributable failures | Every proposal cites a session ID and one-line paraphrase; no failures means no E-track edit. Keep explicit user-directed authoring separate. |
| 6 | Session evidence collection and reporting | Use the collector, keep audit artifacts under mktemp `REPORT_DIR`, cite IDs plus paraphrases; no direct raw-history reads or digest quotes. |
| 7 | Model recommendation and execution | Recommend a workload profile with supported candidates and escalation conditions; respect user choices and distinguish advice from actual switching. Inheritance is a fallback, not proof of fit. |
