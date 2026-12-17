## What does this PR change?

A short summary of the change.

## Why?

The motivation — what problem it solves or what it improves.

## Type of change

- [ ] 🐛 Bug fix (skill behaves correctly again)
- [ ] 💡 Review or verification workflow
- [ ] 🧪 Autonomous improvement or evaluation
- [ ] 🗂️ Project memory behavior
- [ ] 📖 Docs / README
- [ ] 🔧 Other

## How was it tested?

Describe the task, relevant constraints and observed result. For experiments, compare the baseline and selected candidate, mention any failed checks and explain why the search stopped. Identify the host and mode if they affect the result.

If memory behavior changed, note which cases you tested:

- [ ] No `.dual-brain/MEMORY.md`
- [ ] Valid project memory
- [ ] Hot / Warm / Cold / Archived tier behavior
- [ ] `refs`, `last_referenced`, and `last_verified` metadata
- [ ] Stale or contradictory memory
- [ ] Overgrown memory requiring compaction
- [ ] Sensitive content in memory
- [ ] Trivial task with no memory update needed

## Checklist

- [ ] The workflow respects the requested scope, reconciles material findings and verifies the final state.
- [ ] The `description:` frontmatter still accurately reflects when the skill triggers.
- [ ] README is updated if behavior changed.
- [ ] Memory writes, if any, are in scope and preserve only durable, non-sensitive decisions.
- [ ] `.dual-brain/MEMORY.md` is treated as advisory context, not absolute truth.
- [ ] Memory compaction, if relevant, keeps decision-value, updates tiers, and archives stale noise.
- [ ] For improvement tasks, I checked the baseline, constraints, final outcome and reason for stopping.
- [ ] I tested this against at least one real task.
