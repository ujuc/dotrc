---
name: 🐛 Bug report
about: Report an incorrect review, experiment, verification result or memory update
title: "[Bug] "
labels: bug
assignees: ''
---

<!-- Remove secrets, personal data and private inputs. For a vulnerability, follow SECURITY.md instead of filing a public issue. -->

## Task and scope

What did you ask Dual-Brain to do? Include a short, sanitized prompt. Was this a read-only review, a targeted fix or an improvement task? Which changes were allowed?

## Reproduction

Share the smallest input, steps and check that reproduce the issue. Describe the expected result, what actually happened and the impact.

## Experiment evidence, if applicable

- What was the goal? Which checks, thresholds and budget applied?
- What was the baseline? Which candidate did the agent keep, and how did the results compare on the same inputs?
- Which checks failed, were skipped or could not run? Why did the agent stop?
- If the task resumed after an interruption, which state or evidence was lost?

## Review or memory issues, if applicable

Which claim, edit or saved decision was incorrect? If project memory mattered, say whether `.dual-brain/MEMORY.md` existed and what the agent read or changed. Describe any explicit role, order or write restrictions.

## Environment

- Host and version, operating system and skill version or commit
- Native skill, portable prompt or saved instructions
- Model and reasoning mode, including Persistent if confirmed
- Available tools and whether the agent used independent reviewers or local checks

Include only the relevant redacted output. Mark unknown details as unknown.
