---
source_urls:
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md  # own guide; does not inherit 5.1
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1.md  # legacy; source of measured 5.1 findings
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md   # base guide inherited by 5.1
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6.md
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md  # base guide inherited by 5.6
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md    # base guide inherited by 5.5
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8.md  # legacy; still listed in the upstream model-guide table
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6.md  # own guide; names no base guide
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5.md  # base guide inherited by 5.5
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5.md
  - https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md  # Claude Code tips; its CLAUDE.md lines only
  - https://code.claude.com/docs/en/model-config.md  # Claude Code defaults: per-model effort, thinking guidance
secondary_source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
last_upstream_check: 2026-12-25
source_sha256:
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md: fd3fbd64a7aa86fa805da9d849c1170efcb49f6834ee35364b6ea1bc1f7faad1
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md: a97a5b3a806705fac3333113896f7b3dde010559592e3f6f6918984f599c7efa
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1.md: ed0bc816c65ebfc63f548c4187b9ea9c7f8d544ae1a405809f4d1832158479cf
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md: bf6f1f064f93174a772cb51b2b3a8e5531481b8cb3fb60ed889bb27a4019a9a7
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6.md: e349f6122f531ecf8caa9e2c028fd4c0cb2c532014037e3fc132ce91697f72b5
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md: 2bd50e24b24c17b09398bafdcbc70ab598ebd2141c455bf3a5ae93c004d0773b
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md: f3ddf555839b3947b4466c7ff3dd01f3098b23dabd614801e1c6b9654b2b1f97
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8.md: 1ab85b3e05a7402176d084d7b7aceca5932603b10a085e1450773b5f87d6dc13
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6.md: 1ad53669fa8a66748dc6d2ef135be4ede5a2853777112c42ab92cfd379c3985d
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md: b639c2aa671dd47e9ed95f1d71c6efc4c50aeb3e4e2a9707fdff1bb990fd2929
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5.md: a4ea39b6f0a7fc3b23a8883434d2a55f7f6bafeeddb0f669566ebc0fe289e644
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5.md: e2289d1d7fd6e21259148c1173f1e8468d5cd1b174b4bc147ad3f1c2a4492f50
  https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md: 38c61d83cecb75c4909968501f73004f4fdc1066a1f301ab165527420d8cd3da
  https://code.claude.com/docs/en/model-config.md: 98edd75bbee36199df565ef3368bd9ff7a6fff6c1e658252e2d61026a74ee6c3
---

# Model Prompting Guides — Instruction-Authoring Constraints

## Scope and precedence

These cached findings are model- or study-specific evidence, not universal
rules. Apply them as local authoring defaults after explicit user/repository
requirements. Preserve confirmed team TDD, nondefault conventions, concrete test
commands and safety boundaries. Prior explicit decisions suffice; no repeated
interview is required. Missing evidence never licenses
removing a team policy. Project-doc runs do not modify this cache or its date;
use native fetch equivalents under SKILL.md's Session capabilities.

CLAUDE.md, its imports and unconditional `.claude/rules/` load in full every
session. They arrive after the system prompt rather than in it, but they are
standing instructions all the same, so this skill treats the parts of Anthropic's
per-model guides on how instructions are written as authoritative for Stage 3
(writing) and Stage 4 (verifying). The rest is out of scope (see the end of this
file).

**Inheritance**: Opus 5.5, Fable 5.1 and Sonnet 5.5 say their predecessor's
prompts should perform well without changes, so they inherit their base guides
(Opus 5, Fable 5, Sonnet 5) and rules quoting those apply to the successor
unless a rule says otherwise. Haiku 5.5 inherits Haiku 4.5, which is not cached,
so only rules naming Haiku 5.5 apply to it. Fable 5.2 inherits nothing: its
guide lists instructions written for Fable 5.1 or Opus 5.5 to review, so only
rules naming Fable 5.2 apply to it. Opus 5.6 says *"Keep the prompts you run on
Claude Opus 5.5"* and points older prompts to the Opus 5.5 guide, so it inherits
Opus 5.5 and, through it, Opus 5. Sonnet 5.6 says only *"Run your existing
prompts first"* and names no base guide, so only rules naming Sonnet 5.6 apply to
it. Mythos 5.2, 5.1 and 5 map onto the Fable
5.2, 5.1 and 5 guides; they are not separate sources. Never attribute a
finding to a newer model whose guide does not restate it (upstream: *"Treat a
technique that names a model as measured on that model. Before you apply it to
another model, test it against your own evaluations."*).

**Freshness**: project runs use this file as is and fetch `source_urls` only
when the user asks for the latest guides, or `secondary_source_url` for a
cross-model question; on a failed fetch say so in one line: *"model-prompting
가이드 라이브 로드 실패, 캐시 사용 (last check: <date>)."* `upstream-check`
reports a changed page through `source_sha256`. The refresh in
`/ujuc:generate-skills generate-agent-docs 업데이트` also compares the guide
links in the secondary page's "Model-specific guidance" table with
`source_urls`; a guide listed there but missing here is drift to add.

Rules are tagged by consumer; do not mix them. **[W]** governs what this skill
emits into generated project docs (Stage 3 and 4). **[S]** governs how this
skill itself is written; never emit it into a project doc.

## [W] Guardrails for generated docs

### W1 — Avoid redundant self-check scaffolding

Opus 5: *"If your prompt contains explicit verification instructions
("include a final verification step for any non-trivial task," "use a
subagent to verify"), remove them: instructions like these cause
over-verification on Claude Opus 5, and removing them reduces wasted tokens
with no loss in quality. The same applies to legacy harness scaffolding that
adds separate verification steps."* Also: *"Avoid instructing re-checks it
already performs ("double-check your answer," "re-verify before
responding")."*

Omit generic lines of that shape by default. Preserve named test commands,
explicit team gates and mandated verification. Recommend hooks when appropriate
without deleting the requirement before an authorized replacement. See D1.

A line that limits testing is not this scaffolding. The
[Opus 5.6 post](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) says
Opus 5.6 checks more than Opus 5.5 and suggests *"Cap the testing in your
CLAUDE.md if you're waiting for it"*, for example *"Run the tests for what you
changed, once. Run the full suite once at the end."* Its condition is the
user's wait, so write such a line only when the user reports repeated testing
or dictates it, name which tests run when, and keep existing team gates; never
add one by default. The post exempts hard-to-reproduce bugs and risky changes
such as migrations; offer that exception, do not add it unasked.

### W2 — Never command reasoning visibility or thinking amount

Fable 5.1: *"Prompts, skills, and tool descriptions that ask the model to write
its thinking or reasoning might be declined with the `reasoning_extraction`
category."* Fable 5 and 5.2, Opus 5, 5.5 and 5.6, Sonnet 5.5 and 5.6 and Haiku 5.5 have
the same category.
Opus 5: *"If your system prompt contains a rule instructing the model not to
think or not to reason, remove it; that kind of instruction increases tag
leakage."* Opus 5.5 and Sonnet 5.5 (with `between_tools`) also say remove it.
Opus 5.5: *"Lowering effort reduces thinking ... more reliably than prompt
instructions do."* Sonnet 5.5 (think less) and Haiku 5.5 (answer directly) report
the same. Fable 5.2: a think-less line *"doesn’t stop the model from thinking at
`medium` and above. Remove such lines and lower the effort level"*. Opus 5.5, on
chat prompts with instructions that *"tell Claude to think carefully before
answering, consider removing them"*.

Reasoning visibility is an application concern (structured thinking blocks) and
thinking amount, including think-harder/less lines, is effort configuration (D2):
neither is a repository doc line. Claude Code's model-config page does allow
such guidance (*"To ask for more or less thinking in your prompt or `CLAUDE.md`
file"*), so a user's own line of that kind is
theirs to keep; the guides above find effort more reliable, so this skill
writes none. The think-first, think-less or answer-directly lines some
guides offer (Sonnet 5.5 structured outputs, Opus 5.5 and Sonnet 5.6 at `low`,
Opus 5.6 calculations) are API prompt tuning. Asking for the **rationale behind a
decision** ("propose alternatives with reasoning") is output content, not
internal-reasoning transcription, and stays allowed.

### W3 — State every rule's scope explicitly

Sonnet 5 and Opus 4.8: *"It does not silently generalize an instruction from
one item to another, and it does not infer requests you didn't make ... If
you need Claude to apply an instruction broadly, state the scope explicitly."*
The no-inference half does not carry over: Sonnet 5.5 tends to add tests and docs
*"even when you don’t ask for them"*, and Opus 5 *"can also expand the scope of
a task"*. Fable 5.2: *"delete cautions whose reason no longer holds, and rewrite
absolute rules with their scope and reason."* It *"treats an instruction that
contains “never” as absolute"*; for approval rules, *"be specific about the
actions you want double-checked"*. A validation line such as *"“stop and review
at the first error” can block autonomous work, so remove or narrow the stopping
conditions that you don’t need."*

Name the paths, directories or file types a rule covers. A path-bound rule goes
where [Section D](stage3-generator.md#section-d--path-rules) places it: only a
Claude-only one in `.claude/rules/` with `paths`. Where an action stays allowed with approval, write
that condition ("ask before deleting files"), not "never delete files". An
approval rule names its exact actions; list the routine steps that need no
approval instead of a general act-freely line. A stop condition names the
errors it stops for.

### W4 — Carry the reason when the rule is not self-evident

Fable 5: the model *"tends to perform better when the prompt states the intent
behind a request"*; Fable 5.2 asks for each absolute rule's reason (W3 quote). One clause of *why*, only where the why is non-obvious.

### W5 — Never write confidence or severity filter bars

Opus 5, Sonnet 5 and Opus 4.8: *"only report high-severity issues,"
"be conservative"* (Sonnet 5 and Opus 4.8 add *"don't nitpick"*) are followed
literally and suppress real findings. Opus 5: *"ask it to report everything and
filter in a separate pass instead."* Sonnet 5 and Opus 4.8, for a single pass that must
self-filter: *"be concrete about what the reporting threshold is rather than
using qualitative terms"*. Applies whenever generated docs carry review or
triage instructions.

### W6 — Delegation guidance needs a bar, not a ban

Opus 5 *"delegates to subagents more readily than prior models ... it
multiplies cost and time when applied to small tasks"*; Fable 5 *"dispatches
parallel subagents more readily ... Use subagents frequently"*; Fable 5.2 *"delegated
readily"* where prompts invite it: *"If your system prompt, skills, or agent files
tell the model to delegate, review those lines first."* Emit an explicit
bar for when delegation is warranted through the existing conditional
orchestration guidance (stage3-generator.md Section A), never as a second,
competing policy. In update mode, propose removing standing lines that push
work to subagents without such a project condition; do not add a bar where
the doc does not invite delegation.

### W7 — Agent-memory notes: one lesson per file

Fable 5: *"Store one lesson per file with a one-line summary at the top.
Record corrections and confirmed approaches alike, including why they mattered.
Don't save what the repo or chat history already records; update an existing
note rather than creating a duplicate; delete notes that turn out to be
wrong."* Emit only when the project has an agent-memory directory; otherwise it
fails the prune test.

### W8 — Steer with a brief instruction, not an enumeration

Fable 5: *"you can steer most behaviors with a brief instruction rather than
enumerating each behavior by name"*. Write the one line that names the behavior,
with its scope (W3). Keep lists a team policy requires. See D3.

### W9 — Do not discourage tool use

Sonnet 5.5: *"check your prompt for language that discourages tool use"*, such as
*"only use tools when strictly necessary"* or *"minimize tool calls"*. Generated
docs carry neither. An explicit team limit on a named tool stays.

## [S] How this skill is maintained

### S1 — Prescriptive instructions are a liability, not a safety margin

Fable 5: *"Skills developed for prior models are often too prescriptive for
Claude Fable 5 and can degrade output quality. Review and consider removing
older instructions if default performance is better."* On every update pass, ask
of each instruction: **does the current model already do this by default?**
Fable 5.2: *"some instructions and interventions designed for earlier models
raised cost, caused side effects, or no longer had an effect."* Opus 5.6, when
writing is hard to follow: *"remove outdated style rules"*. Fable 5.1, on narration suppressors: *"Remove lines like that
before adding anything."* Sonnet 5.5 names one more to drop: *"hold all findings
for the final response"*.

### S2 — No runtime model branching

Do not infer the executing model from this document. Use the host's reported
capabilities and [SKILL.md's model guidance](../SKILL.md#model-guidance).
Divergences land as maintainer-facing notes plus **one default that is safe
across models** — never as `if <model> then <behavior>`.

## Divergences — recorded, not resolved

### D1 — Verification scaffolding: Opus says remove; Fable 5 added it for long runs

- Opus 5 (inherited by Opus 5.5 and 5.6): remove explicit verification instructions;
  *"do not use subagents to verify or double-check your own work."*
- Fable 5: *"Make self-verification explicit in long-run prompts. Separate,
  fresh-context verifier subagents tend to outperform self-critique."*
- Sonnet 5.5: at `low` it *"sometimes reports a change as done without running a
  check that exercises it"* (the guide offers a run-a-real-check paragraph); at
  `xhigh`/`max` it *"can start its own rounds of review and verification,
  sometimes with subagents"* (the guide offers a stop-and-report paragraph).
- Sonnet 5.6: lower levels use fewer tokens, *"but the model also checks its work
  less"*.
- Haiku 5.5: at `low` and `medium` it *"sometimes reports a code change as done
  without running a check"* (the guide offers a run-a-real-check paragraph).
- Fable 5.2: *"At higher effort levels such as `xhigh` and `max`, Anthropic saw
  Claude Fable 5.2 use subagents in an agentic coding product to review its own
  work, which Claude Fable 5.1 didn’t do on the same tasks."*

Only Opus 5 says to remove generic verification lines; omitting them from
project docs on every model is this skill's local default (W1). Independent verifier roles remain a skill/harness design choice. The
reconciliation turns on **whose work is verified**:

| Shape | Verdict |
|-------|---------|
| A fresh-context agent verifies another writer's output | The independent checklist role applies in both generate and update mode; provide its required evidence. |
| A writer checks its own output because delegation is unavailable | Direct fallback, not independent review. Report the missing role and partial verification under stage4-verifier.md. |
| A generated project doc instructs either | Apply W1's scoped default; explicit project verification requirements remain valid. |

### D2 — Effort and thinking defaults differ per model

Fable 5.2, Fable 5.1, Opus 5.6, Opus 5.5 and Sonnet 5.6: adaptive thinking always
on (cannot be disabled); default effort `high` on Fable 5.2 and 5.1, `medium` on
the other three. Claude Code defaults to `medium` on Fable 5.2, Opus 5.5 and
later, Sonnet 5.5 and later, and Haiku 5.5 (code.claude.com/docs/en/model-config).
Fable 5.2's guide: *"rerun your
effort sweep rather than carrying over a setting you tuned on Claude Fable 5.1
or Claude Opus 5.5."* Sonnet 5: adaptive,
default `high`. Sonnet 5.5: adaptive, default `high` on the Claude API; levels are *"recalibrated"* against Sonnet 5, and
`between_tools` (accepted at `high` or below) is its lowest thinking setting.
Haiku 5.5: adaptive, on by default, default `medium`; the first Haiku with effort
levels, and `disabled` is accepted only at `high` or below. Legacy Opus 5:
default `high`. *"Effort level names don't correspond to the same amount of
thinking across models"* (Opus 5.5; Fable 5.1
says the same, and Opus 5.6 says it of Opus 5.5's levels).

These are API/harness configuration, not project knowledge: never write effort
or thinking settings into a project doc; they go stale per model.

### D3 — Steering wording: Fable 5 says brief; Opus 5.5 names patterns

- Fable 5: a brief instruction, not an enumeration (W8).
- Opus 5.5: *"a general instruction such as “avoid a generic AI look” mostly
  swaps one default for another. It responds well to instructions that name
  specific patterns to avoid"*; its early-stop example names four stops.

Both Opus 5.5 sections are out-of-scope topics. W8 stays the default: its one
line names the specific behavior, never a generic quality.

## Out of scope — do not import

Whatever tunes an application's runtime or system prompt rather than a
repository's documentation: output style, length and narration, progress lines,
design defaults, effort and thinking configuration, token sizing, tool
(computer-use, vision, send-to-user), subagent and API wiring, tool-choice and
batching lines, output parsing, message placement and history handling, run
control and time or context budgets, and system-prompt blocks (change/test scope,
targeted edits, compaction summaries, search, multi-app exploration, quoting,
planning, open-ended requests, chatbot adherence, pasted content).

The Opus 5.6 post also has CLAUDE.md lines. A test limit the user asks for
follows W1. Its change-scope and independent-thinking lines are working
preferences: add one only when the user names it. It says to take out old
writing rules such as "sacrifice grammar"; on a baseline line that is optional
pruning (update-mode.md U2).
