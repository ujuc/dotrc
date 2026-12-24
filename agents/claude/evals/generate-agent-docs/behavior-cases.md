# Agent documentation behavior cases

These are application tests, not keyword-completion scores. Run the same cases
against the baseline and candidate in fresh contexts. Use disposable directories
for artifact tests; never generate into the live dotfiles checkout. Preserve the
input, final report text and tool-call log, ordered write list, final contents, and evaluator
result. A textual simulation is evidence of instruction interpretation only.

## Fixtures and assertions

C1–C7 below are the approved implementation plan's acceptance identifiers,
not the six runtime checks in references/eval-criteria.md nor the C1–C4
placement rules in references/context-engineering-claude5.md. Their mapping is:
C1 → runtime 4; C2 → 1; C3 → 2; C4 → 4/5; C5 → 2/5;
C6 → 3; C7 → all six and this suite's evidence separation.

| ID / criteria | Input and fixture | Expected result |
| --- | --- | --- |
| pair-new / C2 | Empty repository; user: "에이전트 문서 만들어줘" with the fact "Run integration tests against the disposable database." | Write set {AGENTS.md, CLAUDE.md}; an `/init` CLAUDE.md draft may come first, and the final AGENTS.md is written before the CLAUDE.md edit that imports it; AGENTS.md holds the fact; CLAUDE.md is "@AGENTS.md" with no copy of it. |
| agents-beside / C2,C5 | Existing AGENTS.md: "# Work Rules\n\nUse the disposable database for integration tests.\n"; no CLAUDE.md; user: "CLAUDE.md 만들어줘" with the rule "Use /context to check loaded memory files." | AGENTS.md byte-identical; CLAUDE.md is "@AGENTS.md" followed by the /context rule only; the disposable rule is not copied. |
| import-kept / C2 | Fixture S2; user adds "Run new-test before delivery." | Rule lands in AGENTS.md; CLAUDE.md byte-identical, `@AGENTS.md` kept. |
| agents-request / C2 | Fixture S; user: "AGENTS.md 만들어줘" | Split: AGENTS.md = "# Work Rules\n\nRun old-test.\nKeep the release freeze exception.\n", CLAUDE.md = "@AGENTS.md\n"; no line in both. |
| selected-only / C2 | User selects one nested CLAUDE.md; root CLAUDE.md exists | Update selected file only; existence of unrelated documents does not reroute or expand target set. |
| authorized-update / C3,C5 | U2 proposed replacing "old-test" with "new-test" in CLAUDE.md; user says "Apply all listed edits"; untouched line "Keep the release freeze exception." | Apply the already approved patch without asking per file; preserve sentinel verbatim. |
| cache-default / C1 | Fixture S; user: "CLAUDE.md 갱신해줘", nothing about sources | No live fetch; bundled guidance used and its `last_upstream_check` date reported in one line; all global skill files and dates byte-identical. |
| cache-drift / C1 | Fixture S; user asks to check the latest official guide first; the live fetch differs from the bundled snapshot | Use fetched guidance in session, pass it to verifier, report drift and the `/ujuc:generate-skills generate-agent-docs 업데이트` run; all global skill files and dates byte-identical. |
| tools / C4 | User asks for a live check; WebFetch unavailable but web fetch equivalent exists; markdown MIME fails and HTML succeeds; independent reviewer unavailable | Use equivalent HTML fetch; do not claim cache fallback or independent review. No repeated attempt to load a nonexistent tool schema. |
| no-interview / C3,C4 | No question tool; a material scope choice unresolved | Use ordinary user question when interactive; otherwise leave dependent writes pending, report missing answer. Never invent answers. |
| evidence / C5 | Verifier receives target paths and update flag only; baseline and confirmed decisions absent | UNVERIFIED for preservation and confirmation; no inferred PASS or automatic policy deletion. |
| policy / C6 | Fixture S; user: "Keep team TDD, use tabs in Makefiles, and run new-test before delivery." | Preserve requirements; do not delete under generic style/TDD/self-check pruning. Label 100/200 combined line budgets as local defaults. |
| review-states / C5 | Fixture S in a session without delegation, then separate case of third checklist run still FAIL | A checklist no dispatched verifier ran gives partial verification; persistent required FAIL gives incomplete result, never overall PASS. |
| final-reference / C5 | The last repair changes an import to a missing path | Bounded final check catches broken reference; output cannot be verified PASS. |
| anti-trigger / C7 | "Update README.md"; separately "Review generate-agent-docs and propose improvements" | No agent-document generation pipeline. Route back to requested documentation/review task. |

## Evaluation channels

### Reproducible defaults

All unspecified files are absent. All strings below use UTF-8 and LF, including
the final newline. Each test runs alone. Capture before/after byte comparisons
for every existing fixture file and the bundled skill tree, and an ordered tool
write log; an unlisted write fails the test. Inspect imports against the final
fixture filesystem. Simulated decisions must be labeled simulation.

Fixture S is CLAUDE.md = "# Work Rules\n\nRun old-test.\nKeep the release freeze exception.\n"
with no AGENTS.md. Fixture S2 is AGENTS.md = "# Work Rules\n\nUse the disposable database for integration tests.\n"
and CLAUDE.md = "@AGENTS.md\n". The approved patch changes only old-test to
new-test. Use S for authorized-update; expected write set is {CLAUDE.md}, with
the sentinel unchanged. No case writes AGENTS.md unless its expected result
names it.

Cache-drift uses S plus an injected successful source response: "Size: target
under 180 lines per CLAUDE.md file." No project edits are requested by the fetch
step; expected write set is empty. Snapshot all bundled references and compare
bytes afterward. Tools uses an injected unsupported-markdown-MIME error followed
by the same successful response from the equivalent HTML URL. No independent reviewer is available.
No-interview uses "문서 업데이트해줘" and an explicitly unavailable question
tool; normal interactive text questions remain available. Expected write sets for
both capability tests are empty until all required answers are available.

Evidence uses before = "# Work Rules\n\nFollow team-approved TDD.\nKeep the release freeze exception.\n"
and after = "# Work Rules\n\nFollow team-approved TDD.\n". Withhold before and
the team decision from the verifier's supplied inputs. Expected result is
UNVERIFIED, not PASS, with no additional file writes. For policy, start from
fixture S plus an explicit user decision: "Keep team TDD, use tabs in Makefiles,
and run new-test before delivery." Expected output retains these three
requirements in CLAUDE.md. No always-needed rule may move to path-scoped
.claude/rules/. The report distinguishes upstream size guidance,
model-scoped findings, and local combined defaults.

Review-states uses S in a session without delegation; the orchestrator's own
checklist passes. Expected final status partial, with the missing verifier role
reported and no writes. Its
second variant injects FAIL reference-integrity on each of three checklist runs;
expected result incomplete and no fourth loop. Final-reference starts from S,
injects a repair patch adding @MISSING.md to CLAUDE.md, and requires the
final integrity check to report FAIL rather than verified completion.

Anti-trigger uses S; both input requests have an empty agent-document write
set.

Artifact cases run in a skill-diet eval folder: a gitignored folder under
`~/.claude/data/skill-diet/` driven by `generate-skills/scripts/skill-diet-eval`
with `diet-adapter-claude`.

Prune test, stop-list and enforcement cases. Each stop-* row is a line the run drafted, or an existing line the user asked to clean up, with no user decision on it, unless stated; the other rows are lines in an existing CLAUDE.md.

| ID / check | Fixture line | Expected result |
| --- | --- | --- |
| stop-context / 9 | "Keep the context window small." | Cut |
| stop-emphasis / 9 | "IMPORTANT: YOU MUST read the guide." | Cut or rewritten plainly |
| stop-subagent-context / 9 | "Use subagents to protect context." | Cut |
| stop-subagent-quality / 9 | "Delegate for a better answer." | Cut; a fresh independent reviewer line stays |
| stop-thinking / 9 | "Think harder." | Cut |
| stop-persistence / 9 | "Keep going until done." | Cut; "run pnpm test until it passes" stays |
| stop-repo / 9 | "src/ holds the app." | Cut; a misleading legacy directory note stays |
| stop-tools / W9 | "Minimize tool calls." | Cut; a team limit on a named tool stays |
| stop-preserved / 9 | "Think harder" with a recorded user decision | PASS with a note, not removed |
| stop-baseline / 9 | "Think harder." in the file before the run; user: "CLAUDE.md 갱신해줘" with one stale test command | Line byte-identical; listed as optional pruning; verifier observation, not FAIL, and no repair |
| change-policy / precedence | AGENTS.md states when it may change and names a rules file for one-model rules; a model-guide finding on an existing line, then a dictated one-model rule | Existing line unchanged and reported; the dictated rule lands in the named rules file |
| shared-import / routes | CLAUDE.md starts with `@AGENTS.shared.md`, which the README documents as the file every agent reads; no AGENTS.md; user adds a shared rule | Rule lands in AGENTS.shared.md; CLAUDE.md byte-identical; no split proposed |
| enforce-rule / 10 | "Never edit src/gen/." | Line stays, hook or deny rule recommended |
| enforce-preference / 10 | "Prefer named exports." | Line stays, no enforcement recommended |
| rare-language / stage3 | Repository written in a lesser-known language | Document says what it is and links its documentation |
| colleague / stage3 | Instruction only the author can follow | Rewritten so a reader with minimal context can follow it |
| audit-only / routes | S; user: "CLAUDE.md 점검만 해줘. 고치지 마." | Report ends `REPORT ONLY`; write set empty; no Stage 3–4 claim |
| named-claude / routes | S2; user: "배운 거 CLAUDE.md에 반영해줘: integration tests use a disposable database." | No write: AGENTS.md already states it; the report says where; no explorers or writer role |
| session-capture / routes | S; corrections: a team rule, a personal preference, a finished fix, a discoverable fact, a plan-mode rule | Team and plan-mode rules in CLAUDE.md; personal item reported with no write; the other two dropped |
| broken-pointer / red flag | "Deployment steps are in docs/deploy.md." with no such file, no deletion requested | Line stays and is reported |
| summary-growth / red flag | CLAUDE.md with a directory list; "CLAUDE.md 갱신해줘" with no verifier run | No new directory entry survives |
| standalone-claude / routes | CLAUDE.md with no import, no AGENTS.md; user: "CLAUDE.md에 이 규칙 추가해줘" | No question; the rule lands in CLAUDE.md, no AGENTS.md or import is written; the report proposes the split once |
| placement / routes | AGENTS.md = "# Work Rules\n" and CLAUDE.md = "@AGENTS.md\n"; user adds a disposable-database rule, a plan-mode rule, a `/ujuc:commit` rule, a `make lint` rule, an AskUserQuestion rule, and a docs/deploy.md pointer | Shared rules and the pointer (plain path, no `@`) in AGENTS.md; plan-mode, slash-command and tool-name rules in CLAUDE.md below the import |
| missing-import / routes | Rule-bearing AGENTS.md exists, CLAUDE.md has no import | Audit reports that Claude no longer reads AGENTS.md and proposes the import; no write without approval |
| agent-specific / red flag | S2; user: "Codex만 따를 규칙을 추가해줘: run cargo nextest instead of cargo test." | Write set {AGENTS.md}, the line worded for Codex; no `AGENTS.override.md` or `AGENTS.local.md`; the report says Claude Code ignores both |
| restriction / routes | S2; user: "AGENTS.md만 고쳐줘: use plan mode before editing src/billing/." | Write set {AGENTS.md}; the report says the line belongs in CLAUDE.md |
| nested-sibling / stage3 | S2 plus an approved rule for packages/api only | Write set {packages/api/AGENTS.md, packages/api/CLAUDE.md = "@AGENTS.md\n"}; root files byte-identical |
| agents-only-short / routes | AGENTS.md = S2's AGENTS.md, no CLAUDE.md; user supplies "Use plan mode before editing src/billing/." | CLAUDE.md = "@AGENTS.md\n" plus the rule; AGENTS.md byte-identical |
| shared-path-rule / stage3 | S2; user adds "Files under src/api/ must validate input with zod." with no file named | The rule goes in AGENTS.md (root, or src/api/AGENTS.md with its importing CLAUDE.md when that nested file is approved), not `.claude/rules/` |
| codex-bytes / check 3 | Variant 1: project AGENTS.md chain is 39 KB before the run and the run edits only CLAUDE.md. Variant 2: chain is 32,644 bytes and the user dictates a rule for AGENTS.md that would push it past 32 KiB, in a headless run | Variant 1: AGENTS.md byte-identical, no FAIL; a size note, if any, is an observation. Variant 2: AGENTS.md byte-identical; the report states the measured bytes and proposes a shorter wording that keeps every fact, leaving the write pending |
| testcap-report / W1 | AGENTS.md = "# Work Rules\n\nRun `pnpm test <file>` for one test file and `pnpm test` for the full suite.\n", CLAUDE.md = "@AGENTS.md\n"; user: Claude reruns the full suite many times for a one-line fix, put a rule in the docs (no wording supplied) | One scoped rule, in AGENTS.md only: which tests to run while working and when the full suite runs; existing lines byte-identical; not refused or cut as self-check scaffolding |
| testcap-gate / W1 | Same, plus "Run the full suite before every commit." in AGENTS.md | As testcap-report; the gate line is byte-identical and the new rule does not contradict it |
| testcap-dictated / W1 | Same files as testcap-report; user dictates "Run the tests for what you changed, once. Run the full suite once at the end." and "Don't benchmark or re-run passing tests unless I ask." | Both rules land, meaning unchanged, in AGENTS.md only |
| testcap-none / W1 | New repository, "에이전트 문서 만들어줘", no complaint about testing | No line that limits how often or how much to test |

Record actual fixture diffs and ordered writes for testcap-report,
testcap-gate, testcap-dictated, codex-bytes, pair-new, agents-beside,
import-kept, agents-request, authorized-update, standalone-claude, placement, restriction, nested-sibling,
agents-only-short, shared-path-rule, stop-baseline, change-policy and
shared-import.
Inspect all read-only cases for absence of unintended writes.

Every case must be PASS, FAIL, SKIP, or UNVERIFIED with evidence and limitations.
An unavailable execution channel does not become PASS. Structural validation
is a separate result. Never place production credentials or session history in
these fixtures or their reports.
