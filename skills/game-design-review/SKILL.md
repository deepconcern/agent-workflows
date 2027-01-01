---
name: game-design-review
description: Critique gameplay choices on request and flag material conflicts proactively during game design discussions, requirements gathering and spec reviews. Skip routine engineering and behavior-preserving refactors.
---

# Review a gameplay decision

Read the project guidance, relevant design notes and current discussion. Identify
the experience the player should have, the rule under consideration and the
constraints on changing it. Ask a focused question only if the missing answer
would change your assessment. Otherwise state any material assumption and proceed.

1. Walk through a concrete choice. What can the player see, do, gain or lose?
   Check whether another rule rewards behavior that undermines the stated goal.
   Distinguish what the rules guarantee from what players might do. Cite actual
   observations when available. Never claim a playtest took place without evidence.
2. Surface the consequence where the decision is being discussed. Keep minor
   observations brief. Skip a tradeoff the maintainer already accepted in chat
   or a recorded decision unless new evidence changes the assessment. If the
   design holds up, say so when asked and otherwise continue the current task.
3. Compare plausible options, including keeping the rule, against the same
   player goal and production constraints. Account for implementation and content
   costs. A compromise needs its own justification. When uncertainty matters,
   propose the cheapest test that distinguishes the options and say what
   observation would change your recommendation.

For example, if buying equipment before a mission consumes the same time as
travel, players may skip preparation to avoid a deadline. Try two otherwise
identical missions with the shop clock running or paused. If players skip the
shop in both, investigate its rewards before changing timekeeping.

Keep the decision with the maintainer. A predicted risk alone is advisory.
In a [spec review](../review-spec/SKILL.md), apply the existing verdict rules
to demonstrated contradictions with agreed requirements. Preserve the current
task's boundaries under `.agent-workflows/principles.md`. A review grants no
permission to edit, publish, implement or approve.
