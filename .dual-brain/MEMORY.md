# Project Memory

## Hot Memory

- [decision][refs:1][last_referenced:2026-12-12][last_verified:2026-12-12] A requested optimization starts from a goal and evaluation criteria. Keep the best verified result within budget. Persistent can extend the search on GPT-6.3 Astra. Other models follow the same checks. Keep trial checkpoints separate from project memory. Evidence in SKILL.md, references/improvement.md and benchmarks/VALIDATION.md.
- [decision][refs:4][last_referenced:2026-12-12][last_verified:2026-12-12] Keep Dual-Brain capability-based: inherit selected models, overlap independent review, and reconcile dependent findings before delivery. Native delegation, local passes, and conversation-only review must reflect actual available tools. Evidence: SKILL.md and references/runtime.md.
- [decision][refs:2][last_referenced:2026-12-12][last_verified:2026-12-12] Right reviews macro design and cross-component behavior; Left checks micro contracts and failure paths. Verify affected final edits and resolve material findings before delivery. Evidence: SKILL.md.
- [constraint][refs:2][last_referenced:2026-12-12][last_verified:2026-12-12] A clean review is successful. No finding quota, speculative edits, or bookkeeping-only memory writes after unchanged repeated reviews; supported in-scope bugs still warrant fixes. Evidence: SKILL.md and benchmarks/VALIDATION.md.

## Warm Memory

- [decision][refs:3][last_referenced:2026-12-12][last_verified:2026-12-12] Generate PORTABLE.md from core, improvement, runtime and memory sources. The user prefers sending installer instructions to the main xAI Grok Bot and Meta Muse so they fetch, save/update, and verify the skill themselves. Distinguish reusable installation, saved documents, session-only use, and actual runtime validation; do not infer Muse paths from Muse Code. Evidence: user instructions on 2026-11-07, prompts/install-grok-bot.md, prompts/install-muse.md, and references/platforms.md.
- [constraint][refs:3][last_referenced:2026-12-12][last_verified:2026-12-12] Report correctness, latency, and usage separately. Structural checks and smoke tasks do not establish cross-model performance; historical token totals were withdrawn. Evidence: benchmarks/RESULTS.md and benchmarks/README.md.
- [decision][refs:1][last_referenced:2026-10-13][last_verified:2026-10-13] Benchmark original tests remain intact; transcript wording and skill/test text cannot substitute for implementation evidence. Continuity tasks must not penalize explicit user overrides. Evidence: benchmarks/bench.py, benchmarks/evaluators/evaluate.py, and benchmark regression tests.

## Cold Memory

## Archived Decisions
