---
source_urls:
  - https://platform.claude.com/docs/en/models/overview.md  # current lineup: changes when a model ships
  - https://platform.claude.com/docs/en/build-with-claude/effort.md
  - https://claude.dev/blog/which-claude-model-should-you-build-with.md
  - https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md
last_upstream_check: 2026-12-22
source_sha256:
  https://platform.claude.com/docs/en/models/overview.md: 1eb4d520c2aee253ca3a435bf01e12d55302697659980238385c2e110e6e439b
  https://platform.claude.com/docs/en/build-with-claude/effort.md: e26fd27126cd8d93f82949d991bc7ff6ae5a84983332cc127affe37e43a9dc09
  https://claude.dev/blog/which-claude-model-should-you-build-with.md: e054c95cddc54fa97b3acd4655e64f60df1a723a892d1c9b73c17fbb8b35d022
  https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md: 538980935d4382f182b1c16862829f52d40d1a447a285df73bca690b26d35f50
---

# Workload-Based Model Selection

Local recommendation policy. Profiles describe work, not API model IDs. Check
host availability before selecting a model.

## Starting profiles

| Profile | Choose for | Claude candidate | Move up when |
| --- | --- | --- | --- |
| **Lightweight** | Clear, repeatable extraction, classification, routing, formatting, exact lookups, reporting a deterministic check, or side-task workers that search files, read logs or summarize | Claude Haiku | The task needs interpretation, state-changing decisions, or coordination across files. |
| **Standard** | Bounded tool use, routine commits with known scope, local fixes with clear acceptance criteria, focused exploration, repeated, well-defined agent tasks such as investigation, checklist review or drafting | Claude Sonnet | Requirements conflict, changes cross components, or preserving semantics needs substantial judgment. |
| **Advanced** | Multi-file implementation, difficult debugging, nuanced writing, semantic/security review, synthesis; the default when no row clearly fits (between two named rows, ask per Dispatch routing step 2) | Claude Opus | Long-horizon dependencies, costly ambiguity, or a reproduced reasoning failure exceeds this profile. |
| **Frontier** | Major refactors and migrations, architecture planning, leading many subagents, deep research, long unattended runs, or Advanced at `high` still falls short | Claude Fable | Reassess inputs, tools, scope and stopping conditions; the top profile is not an unlimited retry budget. |

Start with the profile that fits the current step. Apart from the Frontier
row's named triggers, a task's length, number of agents, or the parent's model
alone does not determine its profile. A strong
coordinator can delegate a narrow worker at a lower profile; simple shell
execution does not need the coordinator's full reasoning capacity.

## Selection and escalation

1. Honor task-specific user model choices, privacy/local-only constraints, budget,
   and required tools or input modalities. Keep explicit evaluation targets
   separate from the orchestrating model.
2. Classify ambiguity, dependency breadth, consequences of a wrong decision, and
   how directly the result can be verified. Use each skill's recommendation as a
   starting point, then adjust for the actual input.
3. Resolve the profile to an available Claude model. Use the host's accepted
   identifier, not a profile label in native `model` fields. Local policy: use
   the newest Claude model for the role; a newer model replaces the older one in
   the table after a capability check.
4. Choose reasoning effort separately, only where supported: lower for explicit
   procedures, moderate for bounded reasoning, higher for difficult inference.
   Effort names and defaults vary by host and model, and a level name does not
   mean the same amount of reasoning on a different model; re-check a level
   carried over from another model. Raising effort does not add missing tools,
   context capacity, or permissions.
5. If verification exposes a reasoning gap, first rule out missing inputs,
   unavailable tools and environment errors. Then escalate in this order, keeping
   the same acceptance criteria and the owning workflow's retry limit: give the
   model a way to verify its own work (test, build, script); raise effort one
   level; move to the next profile at a lower effort than the smaller model
   used. Past `high`, test the next profile instead of `xhigh`/`max`. Do not
   spend another model call on an unchanged missing input.
6. Compare cost per successfully completed task, including
   handoff and retry overhead. Neither the cheapest token price nor the highest profile guarantees
   the cheapest successful run. Do not launch a worker for a trivial command
   when dispatch/context-transfer cost dominates. Switch a session's model at a
   natural break: the prompt cache belongs to the model that wrote it. On the
   API, changing top-level effort between requests can also invalidate the cache;
   a per-message effort change (beta) keeps it.

Independent review needs a separate context with the relevant evidence. It may
use the same model; changing model names alone does not create independence.

## Recommendation versus execution

Every skill/agent should state a starting profile and a concrete escalation
condition. Keep this guidance in the body; do not invent frontmatter keys or
replace a real model ID with `standard`, `advanced`, or another profile name.

Model omission is an execution fallback, not a workload recommendation. When the
host supports a permitted per-agent selection, apply the resolved model through
that native interface. If the current session cannot switch models, give the
recommendation and disclose the effective model or that it is unknown. Continue
within existing capability/permission limits; never claim a recommendation
changed the running model. Do not silently replace an explicitly requested model.

Give a short user-facing recommendation when asked, when choosing a worker, or
when the profile differs materially from the current setup. State it once per
stage, not before every command. For example:

> 이 작업은 변경 범위가 정해진 표준 실행 수준이므로 Sonnet을 권장합니다.
> 변경 분류나 충돌 해결에 복잡한 판단이 필요하면 Opus로 상향을 권장합니다.

When switching is unavailable:

> 이 작업에는 Sonnet 수준을 권장합니다. 현재 세션에서는 모델을
> 전환할 수 없어 기존 모델로 진행하며, 실제 모델이 바뀌었다고 보고하지 않습니다.

## Dispatch routing

A skill that dispatches a worker through the host `Agent` tool resolves the
profile to these call arguments. Never write them into frontmatter.

| Profile | `model` / `effort` | Typical work |
| --- | --- | --- |
| Lightweight | `haiku` / `medium` | Deterministic checks, structured extraction, commits touching ≤2 files and ≤40 changed lines |
| Standard | `sonnet` / `medium`; `high` when `medium` falls short | Bounded implementation, multi-file commits, focused exploration, research partial reports |
| Advanced | `opus` / `medium`; `high` when `medium` falls short | Component design, implementation, synthesis, verification, semantic review, brownfield debugging, humanizer strict verifiers |
| Frontier | `fable` / `medium` (also after an Advanced `high` failure, per step 5); `high` for long unattended runs or a `medium` shortfall; `xhigh` only after a measured gain | Planning and refactors at `medium`, the long unattended part at `high` (the playbook starts at medium; the Fable 5.2 guide starts at `high` and gives `high` to long unattended runs) |

Procedure:

1. Classify the step with the skill's stated rule and tell the user in one
   line which profile was chosen and why (예: "파일 1개, 12줄이라 Lightweight(haiku)로 초안을 뽑습니다").
2. If the step sits between two rows, ask with `AskUserQuestion`; the options
   are the two rows.
3. Call `advisor` at most once, only when the choice materially changes cost
   or outcome and the evidence does not settle it.
4. Pass `model` and `effort` as `Agent` arguments. An explicit user model
   choice for the session or task wins over the table.

Read-only roles dispatch as `Explore` (no `Edit`/`Write`; `Bash` available) and
return their report as text for the caller to write. Roles that must write
their own files dispatch as `general-purpose`. Role instructions live under the
calling skill's `references/roles/` and the dispatch prompt begins with
"Read `<absolute role path>` first and follow it."

## Agent teams

For a lead coordinating several workers ([multi-agent scaling post](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/),
[model-choice playbook](https://claude.dev/blog/which-claude-model-should-you-build-with/); last checked 2026-11-10,
playbook 2026-12-22):

- Playbook: use an Advanced or Frontier lead with Standard workers only for
  work bigger than one context window; skip it for one chain of dependent steps.
- The lead splits and assigns; workers check with the lead when a task is unclear.
- Workers coordinate, including those questions, through shared state (in the
  post, a database and Git); each writes only to its own branch or workspace,
  and a separate step merges.
- An objective check (tests, build, validator) decides when work counts as done.
- A guard block on the lead stops the team until a person reviews it; a block
  on a worker removes that worker.
- Agents tend to give up early on hard problems; a person re-checks an
  "infeasible" verdict before the work is dropped, since human encouragement
  keeps agents from stopping too early.

For any skill that hands work to a worker or reviewer
([Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/),
[verification post](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/);
last checked 2026-12-09):

- Offer the worker with the condition that makes it pay and let the lead
  decide. On the post's support-desk benchmark a required hand-off cost about
  55% more per ticket than the same worker offered, and the lead often repeated
  the worker's lookups.
- Split work by the context each part needs, not into a fixed roster of topic
  specialists: one agent using skills often did better than a predefined team.
- Tune the one reviewer through its role file instead of stacking a second
  reviewer over the same work; a second opinion on one low-confidence finding
  is not that. A repeat round gets the earlier findings and failures, not a
  fresh start.

Local inference, not from the posts: a role file here earns its place through
a read-only/write split, parallel work or an independent check. In Claude
Code, parallel writers use `isolation: "worktree"`, least privilege comes from
permission rules and the sandbox, and the auto-mode classifier is the
pre-execution guard.

Local measurements (2026-12-09, Opus 5.5 lead, isolated `claude -p` runs on
fixed fixtures; n is runs per arm). Measure a hand-off this way before
requiring it or dropping it:

| Hand-off | Result | Decision |
| --- | --- | --- |
| `commit` message draft: required Sonnet worker against the lead drafting, 3-file and 14-file diffs, n=3 each | The worker added a 25–30k-token call, 22% more lead input on the small diff and 9–12 s per commit (23–52% more in dollars, which cache state makes noisy), and its messages were no better. The lead never used the offered worker | Offered |
| `humanizer` Korean monolith: worker against inline, 2 inputs, n=2 each, blind pairwise judge | Cost within 3%. Inline dropped a hedge and hardened the claim in 2 of 4 outputs; the worker did in none | Required |
| `generate-agent-docs` writer: worker against inline, n=2, scored by the verifier | Inline cost 28% less and drew a verifier FAIL in both runs; the worker drew none. Inline read 2 and 4 of the role's 6 rulebooks; the worker's reads were not counted, so the cause is unconfirmed | Required |
| `generate-agent-docs` second reviewer: documents-only reviewer after the verifier, 12 seeded defects in 2 document sets, 5 runs per role | The reviewer found no defect the verifier missed. Untested: a verifier given wrong inputs | Removed |

Effort measurement (2026-12-22, Opus 5.6 at `medium` against `high`, isolated
`claude -p` runs, scored by script against seeded defects; the rule set before
the runs was to lower only if `medium` equalled `high`):

| Task | `medium` | `high` | Reading |
| --- | --- | --- | --- |
| Review of a 180-line Python file (10 defects), `generate-agent-docs` verifier role (9 defects), debugging a small Python package (5 hidden checks); n=3 each | 72/72 | 72/72 | Every run was perfect, so these tasks cannot separate the levels |
| Read-only review of a 900-line Rust installer, 14 subtle defects, n=4 | 33/56, 61 s | 34/56, 79 s | One extra hit is within noise. All eight runs missed the same five defects, so more effort did not reach them |

`medium` did not strictly equal `high`, so the rule alone kept `high`. The user
chose `medium` on 2026-12-22 because the one-hit gain is within noise and costs
about 30% more time. Hard brownfield debugging was not measured: raise it to
`high` when `medium` falls short.

## Source basis

Repository policy inferred from vendor descriptions. Last checked: 2026-12-22.
`upstream-check` compares the pages in this file's frontmatter; a new model
changes the overview, so re-check the tables above against it, look for that
model's own guide or post, and replace the older URL in `source_urls`.

- [Claude model overview](https://platform.claude.com/docs/en/models/overview)
  and [cost and intelligence guidance](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence):
  compare cost per completed task; a stronger model may avoid retries. Claude
  Mythos 5.2 is Fable 5.2 for verified organizations, not a separate candidate.
  The overview: *"Use Claude Fable 5.2 for demanding reasoning and long-horizon
  agentic work, or when your evals on Claude Opus 5.6 at higher effort still
  fall short."*
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort): start
  Sonnet 5.6 at `medium`, and go higher when that is not enough.
- [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2):
  effort, early stopping, subagents and earlier-model instructions for Fable
  5.2. Fetch it live; read the [2026-12-22 backup](prompting-claude-fable-5-2.md)
  only when the fetch fails, and say so in one line.
- [Which Claude model should you build with](https://claude.dev/blog/which-claude-model-should-you-build-with/):
  start on Opus 5.5 at medium; move down for well-scoped or side tasks; move up
  to Fable 5.2 *"when Opus 5.5 at high still falls short, or for long unattended
  runs"*; adjust effort before switching models. The post still names the
  5.5 models.
- [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/):
  the 5.6 update: start Opus 5.6 at `medium` and re-test levels carried over from
  5.5; *"Try low on tasks that you can quickly check"*; Fable 5.2 for leading a
  large team of agents or days of unattended work.
