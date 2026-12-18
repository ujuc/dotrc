# Skill routing

Boundaries for requests that more than one skill could claim. Invoke the skill the matching line names.

- Checking an existing skill for defects (점검, 감사, 개선, 최적화) goes to `ujuc:skill-improver`, which also applies the mechanical fixes it finds. A change the request already names (생성, 수정, 업데이트, 최신화, 다이어트) goes to `ujuc:generate-skills`.
- A skill diet (다이어트, diet) goes to `ujuc:generate-skills` Diet mode, which applies the skill-diet procedure itself. A one- or two-line edit to an existing skill is the exception to the line above: it goes to `skill-diet:skill-diet`, which is otherwise invoked directly only when the user types it.
- A skill-diet eval stays with `ujuc:generate-skills` Diet mode, and a behavioral check of a skill (스킬 테스트, eval, baseline) runs inside a `ujuc:generate-skills` Update or Create run (Behavior baseline, then Step 5); a check with no change is not run on its own, so say so and offer an Update run or a `ujuc:skill-improver` audit. `superpowers:writing-skills` takes none of these requests: creating, editing and verifying a skill follow the lines above.
- A request to create or change AGENTS.md or CLAUDE.md goes to `ujuc:generate-agent-docs`, which runs the built-in `/init` itself when both are missing; invoke `init` directly only when the user types `/init`.
