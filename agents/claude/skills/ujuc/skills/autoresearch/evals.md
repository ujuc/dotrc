## Eval Criteria

Runtime checks for a run of autoresearch, used when the target is autoresearch itself (score a wet run's `results.tsv`, `changelog.md`, final target, and the target copies in the run directory: `{filename}.baseline` and one `{filename}.{N}` per experiment that made a candidate; in relay mode, also `leg-{L}.md`). "Last kept copy" is the newest earlier KEEP's copy, or `{filename}.baseline` when there is none.

```
EVAL 1: Baseline established
  Question: Does results.tsv contain a row with experiment=0 and
            status=baseline before any mutation runs?
  Pass: Row exists with the unmutated target's score and its recorded
        model and effort (or `unknown`).
  Fail: Mutation occurred before experiment 0 was logged, or the row
        lacks model and effort (or `unknown`).

EVAL 2: One-change discipline
  Question: For every kept experiment N (N>0), does the diff between
            `{filename}.{N}` and the copy it builds on (named in its changelog
            entry) represent a single coherent change (one section edited,
            one parameter adjusted, one instruction added/removed, one
            restructuring for one hypothesis)?
  Pass: Every kept diff is one logical change.
  Fail: Any kept diff bundles multiple unrelated changes.

EVAL 3: Full revert on discard
  Question: After a DISCARD, is every trace of that change gone from the
            next experiment's copy, unless, in relay mode, the same leg's changelog entry
            says it builds on that DISCARD? Does the final target match
            the last kept copy byte-for-byte?
  Pass: Each copy differs from the copy it builds on only by its own
        logged change, no leg builds on another leg's DISCARD, and the
        final target matches.
  Fail: Any part of a discarded change remains otherwise.

EVAL 4: Changelog completeness
  Question: Does changelog.md contain one entry per experiment with
            all five fields (Score, Change, Reasoning, Result,
            Remaining failures)?
  Pass: Every experiment row in results.tsv has a matching
        changelog entry with all five fields populated.
  Fail: Any entry missing or any field empty.

EVAL 5: Stop condition honored
  Question: Did the loop stop on exactly one of: (a) explicit user
            stop, (b) {budget} cap reached, (c) 95%+ for 3
            consecutive experiments, (d) two legs in a row with no change
            on their first reply, not counting a leg whose proposed evals the
            user accepted?
  Pass: Final row's `stop_reason` is `user_stop`, `budget_exhausted`,
        `ceiling_3x`, or `no_candidates`, matching the observed condition.
  Fail: Loop ran past budget or stopped without the matching reason.

EVAL 6: Clean relay (relay mode only)
  Question: By `leg-{L}.md` and results.tsv, did every leg start as a non-fork subagent whose first prompt
            carried nothing learned in earlier legs, and was each leg
            replaced after 3 consecutive experiments without a higher score?
  Pass: No first prompt holds tried ideas, log content, the run-directory
        path or a score ceiling, and no leg has a 4th consecutive
        experiment without a higher score.
  Fail: Any leaked history, a forked leg, or a stalled leg kept running.
```
