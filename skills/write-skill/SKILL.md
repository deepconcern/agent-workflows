---
name: write-skill
description: Create or revise a reusable agent procedure when its trigger or expected behavior needs defining. For a single task use the existing procedure.
---

# Write a portable skill

1. Start with a real request and a near miss. Identify the input an agent can inspect, the result a caller can check and the failure that prompted the change. If a neighboring skill already owns the task, extend it. Ask about missing decisions that would change the result.
2. Write the evaluation pair before the procedure. Specify expected observations, disallowed actions and what happens if a dependency is missing. Try the pair on the current version. Keep project values in the project's AGENTS.md.
3. Put SKILL.md under a lowercase hyphenated task name. Use matching name and nonempty description fields in single-line YAML frontmatter entries. Lead the description with when the agent should act and distinguish the near miss. Quote values with YAML punctuation.
4. Write a short path from input through decisions to output. Give explicit stop conditions for missing authority or evidence. Link to the rule that governs approval or posting. An installed project can read .agent-workflows/principles.md directly. Keep relative links within the skills tree.
5. Name the condition for each optional file. For example, consult a row-format reference only after a parser reports a malformed row. A network failure needs different evidence. Keep examples under the owning skill. Leave provider commands optional.
6. Run [review-skill](../review-skill/SKILL.md) on the candidate and record the pair's outcomes. Deliver the procedure, its examples and any limitations. Do not publish without authority.
