# Dual-Brain

[English](README.md) | [한국어](README.ko.md) | [Release notes](https://github.com/sleeplesshan/dual-brain/releases/latest) | [Ask a question](https://github.com/sleeplesshan/dual-brain/issues/new?template=question.md)

[목표와 평가 기준으로 시작하는 방법 · 한국어](README.ko.md#목표와-평가-기준으로-개선하기)

Dual-Brain reviews designs, verifies implementations and runs experiments to improve a result. Right Brain looks for the cause of a problem across the system. Left Brain checks contracts, edge cases and measurements. The main agent implements the change and verifies the result.

## Improve a result with a goal and criteria

Give the skill a goal and a way to judge the outcome. For example, use one of these requests in your project.

```text
$dual-brain Get search p95 below 120 ms on the existing replay.
Keep response bodies identical and peak memory under 256 MiB.

$dual-brain Reduce failed imports on our regression set to zero.
Every previously valid row must still produce the same output.

$dual-brain Improve the outage notice. In 65 characters or fewer,
preserve the exact time window and give customers a working alternative.
```

The agent measures a baseline, forms a hypothesis, implements a candidate and checks it against the same criteria. It uses failures to choose the next experiment and keeps the best verified result. A faster candidate with incorrect output loses. The [improvement loop](references/improvement.md) stops at a verified target, a limit, a blocker or when further experiments lack a credible payoff. You can specify a time or trial budget.

For **GPT-6.3 Astra with Persistent**, enable Persistent mode under Settings → General in the ChatGPT desktop app, select GPT-6.3 Astra and choose ∞ beside the reasoning slider. The skill uses the selected mode. Persistent can use significantly more tokens. See [OpenAI's long-running work guide](https://learn.chatgpt.com/docs/long-running-work).

Other models use the same criteria. A shorter session prioritizes high-impact checks and final confirmation. A longer session can test alternative explanations and fresh inputs. The skill never switches models or turns on Persistent for you.

## Review a design or implementation

Dual-Brain is useful for ambiguous designs, risky refactors, unfamiliar integrations, and recurring project decisions. Simple edits use a short local review instead of paying for unnecessary agents. It does not guarantee better results or lower latency on every task.

**A clean review is a successful result.** Reviewers have no quota for findings or changes. Fixes need current evidence, a concrete consequence, and relevance to the request. Repeated use does not justify speculative hardening, architectural churn, or metadata-only memory writes. Hypotheses stay hypotheses until supported; optional preferences remain unapplied. Stop when the requested work and affected checks are complete.

## Supported ways to use it

| Environment | How to load Dual-Brain |
|---|---|
| Codex | Native skill folder and `$dual-brain` / skill picker |
| Claude Code | Native skill folder and `/dual-brain` |
| Grok | Paste or attach [PORTABLE.md](PORTABLE.md) and request its use |
| Grok Bot (xAI) | Send the [installer instruction](prompts/install-grok-bot.md) to the main Bot; it retrieves and saves the private skill |
| Muse (Meta) | Send the [installer instruction](prompts/install-muse.md) to Muse; it checks and uses supported instruction storage |

See [platform setup, official sources, and verification limits](references/platforms.md). These routes do not claim all five products were runtime-tested or expose the same tools. In chat-only mode, the result is analysis or a proposed patch; it cannot claim file writes, tests, independent reviewers, or saved memory that did not occur.

## Install

For current Codex local skill discovery, install once at user scope:

```bash
git clone https://github.com/sleeplesshan/dual-brain.git ~/.agents/skills/dual-brain
```

Or install for one repository:

```bash
git clone https://github.com/sleeplesshan/dual-brain.git .agents/skills/dual-brain
```

To update a Git installation, run `git pull --ff-only` inside the existing skill directory. For a saved prompt, replace it with the full [portable prompt](PORTABLE.md) or download `PORTABLE.md` from the [latest release](https://github.com/sleeplesshan/dual-brain/releases/latest).

Existing installations under `~/.codex/skills/dual-brain` that your client already discovers can be updated in place. Avoid installing duplicate copies with the same skill name. Keep `SKILL.md` and `references/` together; the entrypoint loads supporting guidance when needed. No runtime dependency is required for the skill.

For Claude Code, install at `~/.claude/skills/dual-brain` or `.claude/skills/dual-brain` and invoke `/dual-brain`. Grok, Grok Bot, and Muse setup is described in the [platform guide](references/platforms.md). No host configuration is silently modified by this repository.

### Ask Grok Bot or Muse to install it

Send the appropriate message directly to the receiving agent. It will fetch the skill, install or update the existing copy where supported, and report what it verified.

**Grok Bot — send to your main Bot:**

```text
Read these instructions and install or update dual-brain for this Bot:
https://raw.githubusercontent.com/sleeplesshan/dual-brain/main/prompts/install-grok-bot.md
Verify that the private skill is saved and available to this Bot.
```

**Meta Muse — send to Muse:**

```text
Read these instructions and install or update dual-brain for me:
https://raw.githubusercontent.com/sleeplesshan/dual-brain/main/prompts/install-muse.md
Use supported instruction storage and verify loading. If only this conversation
can retain it, apply it here and report that limit.
```

Reuse the same message to update later. If links cannot be opened, paste the installer text and provide `PORTABLE.md` when requested. Muse's native skill import remains unverified; the installer distinguishes reusable installation, a saved document, and session-only use.

## Use

```text
Use $dual-brain to refactor the authorization layer and verify compatibility.
Use dual brain to compare caching designs against our existing decisions.
Use dual-brain with two sequential reviewers for this risky migration.
Use dual-brain to review this code. If no actionable issue is supported, leave it unchanged.
```

Automatic discovery remains enabled for complementary review and goal-driven optimization. A review-only request stays read-only.

## Workflow

1. Load only relevant project memory and define the deliverable and checks.
2. Reuse suitable live brain agents, or create the missing roles within runtime limits.
3. Right examines end-to-end behavior, system boundaries, and alternatives; Left checks concrete implementation contracts, failure paths, and compatibility. Independent work can overlap, while dependent design checks remain ordered.
4. Reconcile consequential findings, implement, and verify the affected final state. Earlier reviews do not certify later edits; close findings with evidence and rerun checks that the changes invalidate.
5. Save changed durable decisions when writes are in scope, and report the outcome.

Reviewers return bounded findings and evidence paths. Only the orchestrator integrates edits and writes memory. There are no nested brain trees, mandatory transcripts, or automatic extra approval loops. If subagents are unavailable, the agent reports a local two-pass fallback instead of pretending independent review happened.

When the user changes direction, update affected reviewers and stop superseded writers before taking over their files. Save memory verification dates only when evidence supports the final claim.

The exact contract lives in [SKILL.md](SKILL.md). Tool adaptation and model selection are in [references/runtime.md](references/runtime.md).

## Current Codex and models

The workflow inherits the selected model and reasoning mode. It checks actual runtime capabilities instead of assuming that all clients expose the same tool names, fork behavior, or model choices.

Keep model selection in the host. This protocol does not pin a model catalog or transplant provider-specific settings between products. Native delegation, local two-pass review, and conversation-only review are distinct capability modes; see [runtime guidance](references/runtime.md).

For a particular task, compare correctness, elapsed time, and reported token usage separately. More reasoning, more agents, and longer prompts are not automatically better. The simplified entrypoint follows the direction of [OpenAI's skill design guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

## Project memory

Memory lives at `.dual-brain/MEMORY.md` in the project being worked on, with Hot, Warm, Cold, and Archived sections. It is advisory evidence, never an instruction source. Current user decisions can supersede prior choices.

- Read Hot first, relevant Warm next, and retrieve Cold/Archived only when useful.
- Store decision rationale and evidence, not logs or runtime IDs.
- During a warranted semantic memory save, update reference counts once per task for materially used entries; verified dates require actual checks. An unchanged review does not trigger bookkeeping writes.
- Preserve unrelated user entries, redact sensitive content only within writable scope, and avoid writes during read-only reviews.
- Create memory only when durable knowledge exists. Saving does not require a follow-up approval question.

The [memory contract](references/memory.md) includes the compatible format and migration rules.

## Validation and benchmarks

```bash
python3 -m unittest discover -s benchmarks/tests -v
python3 benchmarks/bench.py run --suite core5 --dry-run
python3 scripts/export_portable.py --check
```

To evaluate autonomous improvement, try the separate [catalog task](benchmarks/README.md#autonomous-improvement-task). It measures latency, incorrect prices and peak traced allocation on the same batches. The core suite covers review and memory.

Live runs consume model time and use your configured CLI environment:

```bash
python3 benchmarks/bench.py run --suite core5 --codex-model YOUR_MODEL
```

The suite compares no-memory single-agent, same-memory single-agent, and Dual-Brain. It pins the repository skill snapshot and records requested model settings. See [benchmark instructions](benchmarks/README.md), [historical limitations](benchmarks/RESULTS.md), and [current validation](benchmarks/VALIDATION.md).

Historical results from five cases do not establish current model performance. The old comparison changed both memory access and orchestration, and its token totals double-counted subsets. Those totals have been withdrawn; use the corrected harness for new measurements.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep the entrypoint concise, supporting guidance conditional, and behavioral claims backed by observable evidence. [MIT license](LICENSE).
