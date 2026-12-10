# Git Commit Message Guide

Detail for the [commit skill](../SKILL.md). Priority in a message: why > what > how.

## Format

```
<type>(<scope>): <한국어 제목 -다>

<본문: Why / How>

<이슈: Closes #42, Refs #13>

<trailer: Checks, Acked-by, Co-Authored-By>
```

- The `-다` ending is a verb stem plus `다` (`추가하다`, `걷어내다`, `지우다`); noun endings (`업데이트`, `정리함`) and English subjects fail. The dotrc hook checks only the final `다`.
- Subject says what; the body says why. Contrast with the previous behavior when it clarifies intent.

## Types

`feat · fix · refactor · perf · style · docs · test · build · ci · chore` (Conventional Commits 1.0.0). `chore` covers submodule pointers and other housekeeping no other type fits.

## Footer

Two paragraphs, each one blank line below the text before it. Issue lines come first: `<token> #<value>` (`Closes #42`, `Refs #13`). Trailers are the last paragraph: `<token>: <value>`, hyphens for spaces (`Checks: <checks>`, `Acked-by: <name>`, `Reviewed-by: <name>`), with `Checks` first and `Co-Authored-By` last. Measured on git 2.56: an issue line inside the trailer paragraph makes `git interpret-trailers --parse` return nothing.

`git log --format='%h %s | %(trailers:key=Checks,valueonly)'` lists the checks each commit names, `git log --grep='^Checks: none'` finds the ones where none ran, and `git log --invert-grep --grep='^Checks: '` finds commits with no stamp (older, hand-written, merge or revert commits). Some dotrc commits dated 2026-12-10 and 2026-12-11 carry the stamp under its earlier key `Verified`: when a range reaches them, list with `key=Checks,key=Verified` and grep with `-E --grep='^(Checks|Verified): '`. Stamping every commit, `none` included, is upstream practice ([verification post](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/), last checked 2026-12-10); the trailer format, and leaving the stamp out of a repository whose own commit rules define a format or restrict trailers without asking for it, are local policy.

## Breaking changes

Use one notation per commit: `!` after the type or scope (`feat!:`, `feat(api)!:`), or a `BREAKING CHANGE: <설명>` footer (uppercase; `BREAKING-CHANGE` is a synonym). The key has a space, so git does not read it as a trailer: put it in its own paragraph above the trailer paragraph.

## Example

```
feat(skills): commit 스킬에 제목 50자 자체검증을 추가하다

Why:
- 최근 제목이 70자 이상으로 이탈하여 원칙 회복이 필요하다
- 서브모듈 커밋이 이유 없는 관용어로 반복되고 있다

How:
- Procedure에 제목 길이·body 유무·결과 서술 테스트 3단 검증을 삽입
- Anti-patterns 섹션으로 실패 사례를 명시화

Refs #12

Checks: waza 3회 1.000 (고정 입력 재생)
```

## Maintenance

In dotrc, the root `gitmessage` and `.githooks/commit-msg` are authoritative; keep this skill aligned with them on: the type list, 50/72 limits, the `-다` ending, the Why/How body, footer token syntax, the trailer paragraph with its `Checks` line, and breaking-change notation. Stage the skill and source changes in the same commit. Ask before changing `gitmessage`; it is used globally.
