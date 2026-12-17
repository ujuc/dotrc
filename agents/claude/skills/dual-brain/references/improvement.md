# Autonomous improvement

Use this for a requested improvement with observable criteria. Work through the loop yourself. The user supplies the outcome and how to judge it. Derive the experiment from the project and available tools. For ordinary reviews return to the [main workflow](../SKILL.md).

## Establish the comparison

1. Extract the artifact, primary outcome, direction, target if given, non-negotiable checks and any time, cost or iteration limits. If none are given, choose a modest initial budget based on the cost of a check. Extend the search only while evidence justifies it and time and permissions allow. Distinguish a threshold to reach from a request to maximize. For multiple goals use stated priorities. Otherwise prefer improvements that preserve the other outcomes and surface real trade-offs. Never silently invent weights.
2. Choose a representative workload or rubric, a repeatable check and what would count as a meaningful change. Use existing tests, examples and constraints first. State consequential assumptions briefly and start. Ask only if an unresolved choice materially changes what is allowed or what would win.
3. Record the starting state including user edits. Measure it using the same protocol candidates will face. Identify pre-existing failures. For a new artifact, use the first viable draft as the comparison point. Secure a way to recover the original and the current best without overwriting others' work. Reserve time for a fresh final check. If a threshold is already reliably satisfied, finish unless further improvement was requested.

| Goal | How to evaluate | What can invalidate the gain |
|---|---|---|
| Speed or throughput | Profile the end-to-end workload. Match inputs, environment, concurrency and cold/warm conditions. Interleave repeated runs on noisy systems. Report units, sample size, chosen statistic and spread. | Lost work, changed outputs, tail regressions, shifting work outside the timer or gains within run-to-run noise. |
| Fewer errors | Reproduce failures, group by cause, count failures over the same attempts and inspect formerly passing cases. Check fresh inputs from affected groups. | Skipped cases, retries hiding failures, changed denominators, new failures in a critical group. |
| Better output | Turn criteria into concrete anchors with examples of pass and fail. Compare artifacts on identical inputs, hide candidate identity and vary order when feasible. Inspect the actual rendered or consumed result. | A factual error, missing requirement, judge bias or an improved proxy with worse real outputs. Report subjective judgments as such. |

Keep the evaluation independent of the change. Freeze the comparison before selection. When tuning repeatedly, reserve representative unseen cases or a fresh run for confirmation. If the evaluator is wrong, document the flaw, correct it within scope and remeasure affected contenders. Never weaken a test, cherry-pick runs or tune on a holdout and call it unseen.

## Run the next useful experiment

- **Hypothesize.** Start with the biggest observed bottleneck or failure group. Right proposes a mechanism, a different plausible explanation and a prediction that distinguishes them when useful. Left identifies the cheapest check that could disprove it. Prioritize by likely impact, information gained, risk and cost.
- **Implement.** Try a reversible change against a known state. Isolate competing candidates. Use independent work in parallel only when it saves time, and avoid contention during timing runs. A trial can explore an unproven idea without treating it as a defect. The goal does not authorize unrelated edits, paid services, publication or changes to the model itself.
- **Verify.** Run fast discriminating checks first. Compare behavior and required constraints with the baseline. Investigate unexpected results before paying for broader checks. Failed or missing mandatory evidence disqualifies a candidate from verified delivery.
- **Evaluate.** Compare with both the original and the best eligible result so far. Retain a genuine improvement under the agreed criteria. For a tie or noisy result, keep the incumbent and repeat only if it could change the decision. Remove only your own rejected changes. If a hypothesis fails, use the observation to revise the explanation, change approach or stop.
- **Improve.** Continue from the strongest supported option while a feasible, materially different test could advance the goal. If small variations plateau, revisit assumptions or try a different mechanism. Do not keep retrying the same idea or creating extra reviewers.

## Spend longer runs well

On GPT-6.3 Astra with **Persistent** selected, carry the experiment through successive tool results in the same request. Use the extra time for alternative explanations, independent confirmation, difficult cases or a second design when justified. Check remaining budget at meaningful milestones using available time or usage signals. A host limit is a ceiling. Never assume a full day, start background jobs to extend the turn or wait out unused time.

On other models, in fixed-effort sessions or when mode is unknown, apply the same selection rules. With a shorter window, test the highest-value hypothesis first, narrow the search and protect final verification. With more context, compare competing evidence directly. With limited context, keep a compact checkpoint. With no execution tools, evaluate only observable material and distinguish proposals from measured results.

Keep the checkpoint in working context or authorized scratch space, separate from project memory. Record only observable facts, for example

```text
Goal p95 ≤120 ms, identical responses. Same 2k requests per run.
Baseline A 184 ms. B 105 ms rejected, mismatched 3 bodies. Best C 139 ms, parity passed.
Next check serialization time on large responses. 2 trials left including confirmation.
```

Include recovery and evidence locations when relevant. After compaction, interruption or new instructions, check the live state, criteria and remaining budget before continuing. Reuse valid evidence and invalidate stale comparisons. Never persist sensitive inputs or treat a checkpoint as authorization.

## Finish

Stop when the requested target and checks are confirmed, the budget runs out, further trials lack a credible path to improvement, or a genuine blocker prevents progress. Recheck the exact deliverable against required checks and fresh evidence where available. If confirmation fails, withdraw that result, restore and recheck the previous best, and continue if a useful attempt fits. If none qualify, preserve the starting state and explain what remains unmet.

Report the baseline, selected outcome, meaningful change, check results, key rejected trade-off and why you stopped. Separate measured results from estimates, partial gains from target attainment, and artifact performance from the cost of the search. State limitations such as small samples or an unavailable independent judge. Save only durable decisions under the [memory contract](memory.md).
