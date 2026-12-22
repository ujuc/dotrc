---
name: generate-skills
description: "Claude 스킬을 생성하거나 기존 스킬의 구조·frontmatter를 최신 spec에 맞게 업데이트하며, skill-diet 기준의 다이어트를 실행한다. 스킬 만들어줘, 스킬 생성해줘, 새 스킬 추가, 스킬 업데이트, 스킬 수정, 스킬 갱신, 스킬 최신화, 스킬 다이어트, create a skill, update skill, refresh skill, skill diet, generate-skills, /ujuc:generate-skills 요청 시 사용한다. 세션 실패 근거의 자동 개선은 skill-improver, 한두 줄 편집만 skill-diet:skill-diet가 맡고, 스킬 다이어트 요청은 이 스킬로 시작해 skill-diet 절차를 적용한다."
argument-hint: "[skill-name]"
allowed-tools: Bash(printenv DOTRCDIR), Bash(printenv XDG_CONFIG_HOME), Bash(printenv HOME)
---

# Skill creation / update workflow

Tool and model names below are Claude Code examples. Use the active host's file,
patch, fetch, question and fresh-context delegation equivalents, and report a
missing independent role instead of inventing one. These rules also govern
edits to this skill. Paths in this body resolve from this skill directory.

## Model guidance

Use **Standard** for scoped authoring, **Advanced** for conflicting policies or
uncertain evidence, **Frontier** for unresolved cross-workflow decisions and
**Lightweight** for mechanical validation. Resolve a profile to an available
model with [model selection](references/model-selection.md); when the host
cannot switch, recommend one without claiming a switch.

## Mode detection

Read `$ARGUMENTS`, or the user's request when it is empty, and take the first
mode it asks for. Judge what is asked, not a word inside a skill name.

- **Diet mode**: a diet of a skill (`다이어트`, `diet`)
  → Run Step 0 → [full diet](../../../skill-diet/skills/skill-diet/references/diet.md) → Step 5. Eval via
  `scripts/skill-diet-eval` in `~/.claude/data/skill-diet/<skill>-<YYYYMMDD>/` with
  `scripts/diet-adapter-claude` symlinked as `adapter`, `--parallel 2`, a fresh eval folder,
  and the same pinned `--model` for `calibrate`, `run` and `score`. The shipping commit carries `Skill-Diet: <skill-name>`.
  Skip diet.md's "After the diet" step: `skill-diet/` is a vendored subtree, so report what the run showed about skill-diet instead of editing it.
- **Update mode**: a change to an existing skill (`업데이트`, `수정`, `갱신`, `최신화`, `update`, `refresh`)
  → Run Step 0 → Steps U1–U2 → [Behavior baseline](#behavior-baseline) → Step U3 → Step 5 (validation)
- **Create mode**: a new skill
  → Run Step 0 → Step 1 below → [Behavior baseline](#behavior-baseline) → Steps 2–4 in [create mode](references/create-mode.md) → Step 5, ending with its skill-diet pass

When it names only a skill, or asks for none of these, ask which mode and which skill.

## Scripts

Launch them by absolute path: this skill is global, so CWD-relative paths break
outside the dotrc repo. The Rust launchers need `cargo`; the first run compiles. `skill-diet-eval` needs
Node.js 18+.

`<GS>` is `<dotrc>/agents/claude/skills/ujuc/skills/generate-skills/scripts`, with
`<dotrc>` from `printenv DOTRCDIR`; when it is empty, `dotrc` under `printenv XDG_CONFIG_HOME`,
or under `<home>/.config` when that is empty too (`printenv HOME`; zshrc exports both
only in interactive shells). Write the
absolute paths into each command, one command per call: the permission checker
rejects `${...}`, `$(...)`, shell variables and chained commands.

```bash
bash <GS>/init-skill <skill-name> --path <parent-dir> [--with-references] [--with-scripts] [--with-assets]
bash <GS>/validate-skill <skill-dir>
bash <GS>/skill-diet-eval check <skill-dir>   # SKILL.md bytes for the commit message; fails on a broken link or anchor
bash <GS>/skill-diet-growth <skill-dir>       # one line: within budget | diet-recommended | no diet baseline
bash <GS>/upstream-check                      # one advisory line per vendored skill and cached reference; `skill-diet-upstream pull <tag>` only when the user asks
bash <GS>/upstream-check hashes <reference.md> # fresh source_sha256 block, only after reviewing that reference's content
bash <GS>/superpowers-upstream check           # one advisory line for guidance-testing.md
```

## Authority and scope

- Explicit user decisions and repository rules beat optimization defaults. Keep
  concrete test gates, nondefault conventions and safety boundaries; a model
  prompting guide does not override them.
- Reuse approved plans and patches without asking again per file. Ask only for a
  material open choice, new scope, a destructive action, or a rule that demands
  fresh approval, and name that reason.
- A missing companion file is a scope decision, not permission to create it.
- Fetch sources read-only. Unless cache maintenance is the selected task, report
  drift and leave sibling or global caches, settings, catalogs and check dates alone.
- With no question tool, ask in plain text when interactive; when headless, keep
  writes that depend on an unanswered material choice pending.
- Label each guidance claim as upstream requirement, upstream recommendation,
  local policy, or model-specific finding, keeping its scope: a per-file size
  recommendation is not a combined hard limit.
- After renaming a section or role, audit the prose that cites it, not only file existence.

## Evidence levels

| Level | Proves | Does not prove |
| --- | --- | --- |
| Structure/schema | Metadata, paths, parsing, size | Skill decisions or file changes |
| Decision replay | Interpretation of fixed inputs in a fresh context | Real tool runs, delivered questions, a finished pipeline |
| Artifact application | Actual output bytes, write order, preservation | Untested hosts or branches |
| Live integration | The exercised host/tool flow | Other hosts, versions or cases |

- Record PASS, FAIL, SKIP (not applicable) or UNVERIFIED (required evidence
  missing) per check. Neither SKIP nor UNVERIFIED passes; missing required
  evidence blocks the completion claim.
- Mock or keyword-echo scores are plumbing smoke, never behavior PASS. Do not
  compare raw scores across a changed suite, executor or input set.
- Keep exact baseline inputs, fixture bytes and outputs, and rerun the same cases
  on the candidate. If an explicit instruction already makes the baseline pass,
  report the removed contradiction, not an invented FAIL→PASS.
- Give a verifier originals or diffs, scope, facts, user decisions and binding
  repository rules. A blind
  reviewer judges only what its inputs show; missing approval evidence is no
  ground for deleting a team rule. Recheck only the criteria a final repair touched.

## Language policy

- `description` → Korean: Claude picks the skill by comparing its trigger phrases with the user's wording.
- SKILL.md body, `references/`, `scripts/`, init templates → English.
- Keep Korean verbatim where it is functional: `\$ARGUMENTS` trigger keywords,
  Korean examples in description guides, Korean Conventional Commits examples,
  user-facing output text, and target-language corpora or rulebooks.
- Updating a legacy skill: translate Korean body prose to English, keeping the above.

## Step 0: Upstream and spec freshness

This skill stays the authoring controller (Rust validator). Ideas from Superpowers live in
[guidance testing](references/guidance-testing.md); never hand control
to another skill-generation workflow.

1. Run `upstream-check` and `superpowers-upstream check` and relay their lines.
   `upstream-check` also compares each cached reference's `source_sha256`
   with its live pages; for those references that comparison is the only
   freshness check.
2. Use [frontmatter-spec.md](references/frontmatter-spec.md) as cached. Fetch
   its `source_url` and `spec_url` only when step 1 reports it `source changed`
   or the user asks (**[SPEC]** rules exist only at `spec_url`; try the HTML
   page when a Markdown response fails). Diff fields, string substitutions and
   the invocation-control matrix against the spec's Field Reference; use
   verified guidance in-session and report drift. A failed fetch continues on
   the cache with a one-line notice of its `last_upstream_check`.
3. Refresh a cached reference only in an update run whose write scope holds its
   skill, typically the `run:` hint of a `source changed` or `no source_sha256
   baseline` line. Fetch every URL, bring the cached content in line (first
   confirm with the user a change set of more than about 15 lines or any change
   to what the skill does), then replace `source_sha256` with the
   output of `upstream-check hashes <file>` and set `last_upstream_check` and any
   `last verified` heading date in the file to today. Never write hashes or a date for content you did not review.
4. Update a vendored skill only when the user asks.

## Step 1: Capture the use case (create mode)

Ask (AskUserQuestion or plain text) for the problem or scenario, target tools
(built-ins, MCP servers, external CLIs), expected output, trigger phrases users
actually say. Then pick the domain type and structural
pattern in [create mode](references/create-mode.md#step-1-capture-the-use-case)
and confirm the pattern before scaffolding unless the request already named it.

## Behavior baseline

Before editing or drafting, classify the target as discipline, technique,
pattern or reference, and run the smallest scenario that exposes the gap
without the new guidance: three pressure scenarios for a discipline skill,
otherwise one application or retrieval scenario. For an update the unchanged
skill is the baseline, and the scenarios include the cases in
`<dotrc>/agents/claude/evals/<skill>/behavior-cases.md` that cover the rule being changed, when that file exists.
This skill owns those files: when the requested change alters what a case
expects, rewrite that case before the baseline runs, so Step 5 reruns the
same case; never edit a case to make a failing candidate pass.
Before the first full run, score one answer that should pass and one that
should fail with the grader; fix it until both score right, then freeze it for
baseline and candidate.
Keep the prompts and observed result for Step 5, and pick the guidance
form from that failure ([guidance testing](references/guidance-testing.md)).
If the baseline passes, do not invent a failure; a reproduced contradiction
justifies only its scoped correction.

## Step U1: Inspect the target skill (update mode)

Resolve the target from the request (ask if unclear), read its SKILL.md and
frontmatter, note `references/` and `scripts/`, and run
`skill-diet-eval check <skill-dir>` for size and links.

## Step U2: Compare against the latest spec (update mode)

1. **Required fields**: add non-empty `name` and `description`; the update cannot complete without them.
2. **Field compatibility**: separate standard, host-specific and local fields.
   `license` and `metadata` stay standard even when one host table omits them.
3. **New fields**: suggest `context`, `agent`, `allowed-tools` and the like where
   they help; `effort` only with measured evidence, re-checking a level carried
   over from another model ([model selection](references/model-selection.md#selection-and-escalation) step 4).
4. **`description`**: WHAT + WHEN coverage and trigger phrasing.
5. **Structural health**: `skill-diet-growth <skill-dir>`;
   `diet-recommended`, or one idea stated twice, → offer Diet mode.
6. **Redundancy**: run the audit below.
7. **Model guidance**: keep a default profile and escalation trigger in the
   body; inheritance alone is not a recommendation.
8. **Cached references**: a user request naming a reference with `source_url(s)`,
   or asking to act on its drift or `no source_sha256 baseline` report, selects
   cache maintenance: follow its freshness note, fetch the sources, apply
   verified drift, then write its `source_sha256` (`upstream-check hashes
   <file>`) and check date as in Step 0.3.

Summarize the comparison, reuse any approved scope, and ask only about material open choices.

## Step U3: Apply updates (update mode)

Put each change through [Editing a skill](../../../skill-diet/skills/skill-diet/SKILL.md#editing-a-skill),
then edit frontmatter, `description` and body within the approved scope, and go to Step 5.

## Redundancy audit

Run it in Step U2 and after writing a new skill. Cut a line that restates:

- a dispatched worker's role file: keep the rule in the role file, since
  Explore workers load no CLAUDE.md; task inputs, dispatch conditions and inline safety
  gates stay at the call site;
- a sibling skill's procedure: name the skill instead;
- standard LLM or tool knowledge: name the tool and trust its docs.

Keep a duplicate only for an inline safety gate, an unversioned source, or a hot
path. Prefer delete-and-link over rephrasing.

## Step 5: Validate

Fail the workflow if `name` or `description` is missing or empty;
validator warnings do not override this. If `cargo` or `node` is missing, stop and report
the draft as unvalidated: no completion claim. Otherwise, after the last edit and before the final report, run this on the
changed skill with `<GS>` from [Scripts](#scripts), however small the edit or urgent
the request, then fix and rerun until all three pass:

```bash
bash <GS>/validate-skill <skill-dir>
bash <GS>/skill-diet-eval check <skill-dir>
bash <GS>/skill-diet-growth <skill-dir>
```

**Size limits**: place each fact by [level](../../../skill-diet/skills/skill-diet/SKILL.md#levels);
skill-diet's budget decides when to slim, and the validator's 500-line warning
is the backstop.

**Skill-diet pass (Create mode)**: the order is write the skill, pass the
commands above, invoke `skill-diet:skill-diet` (`Skill` tool) on the written
skill, move each fact to the level that skill assigns, then rerun the commands.
Without the tool, read its SKILL.md and report the missing invocation. A full
diet stays a separate Diet-mode request.

**Behavior evaluation**: write 3–6 binary checks under `## Eval Criteria` or in
`evals.md` ([eval guide](references/eval-guide.md)). On the candidate, rerun the
exact baseline scenarios in fresh-context subagents and any tests that assert the
skill's text, recording each evidence level separately; a diet's evidence is its
skill-diet-eval run from Diet mode. Purely mechanical corrections may mark behavior
SKIP with structural evidence.

**Independent review**: when the skill ships `references/` or `scripts/` and the
user did not ask for a quick build, dispatch the blind reviewer in
[subagent guidelines](references/subagent-guidelines.md#reviewer).

**Trigger review**: automation checks form only. Confirm the phrases users say
are in `description` and that it does not lead with generic words ("help",
"manage"); use [trigger tuning](references/description-examples.md#trigger-tuning) when unsure.

**Maintenance**: if repository policy requires skill-improver after edits, run
one targeted batch for the changed skills. Its re-verification is enough: never
recursively invoke authoring or maintenance after self-edits, and a targeted
check is not consent to a full sweep, commit or unrelated cleanup.

## Gotchas

- Manual-only skills retain Korean triggers as the discovery record, even though
  Claude Code does not auto-load their descriptions.
- Preserve `../` in bundled sibling reference links. Standalone distribution
  needs a local adaptation; invocation CWD is never the reference base.
- Forked skills must supply required context rather than assume conversation
  history. Check host behavior in the frontmatter spec.

## Eval Criteria

Use these binary checks with the evidence statuses above.

| ID | PASS condition |
| --- | --- |
| 1 | `name` and `description` are non-empty. |
| 2 | Every concrete reference path in the body and loaded references resolves. |
| 3 | `description` plus optional `when_to_use` covers WHAT and concrete WHEN triggers. |
| 4 | The Step 5 validator exits 0 with no error-severity findings. |
| 5 | Matching-input evidence supports the claimed level and preserves the workflow contract; mechanical corrections use structural evidence, and source-conflict repairs do not invent behavioral failures. |

## Look up the rest

- Create mode Steps 1–4, scaffolding, structure, output and dynamic context → [create-mode.md](references/create-mode.md)
- Field rules, portability, invocation control, substitutions → [frontmatter-spec.md](references/frontmatter-spec.md)
- Writing or tuning `description` → [description-examples.md](references/description-examples.md)
- Degrees of freedom, flowcharts, gotchas, config, hooks, completion criteria → [design-principles.md](references/design-principles.md)
- Workload profile, worker `model`/`effort` → [model-selection.md](references/model-selection.md)
- Explore or reviewer subagents → [subagent-guidelines.md](references/subagent-guidelines.md)
- Eval criteria → [eval-guide.md](references/eval-guide.md)
- Choosing a guidance form, wording micro-tests, pressure scenarios → [guidance-testing.md](references/guidance-testing.md)
- Editing an existing skill, sizing it, or teaching a tool → [skill-diet](../../../skill-diet/skills/skill-diet/SKILL.md), [tool skills](../../../skill-diet/skills/skill-diet/references/tool-skills.md)
