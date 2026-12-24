---
name: review-spec
description: Review a specification issue or privately check a draft before publication. For implementation diffs use review-pr.
---

# Review a specification

Use [Understand It First](../review-pr/SKILL.md#understand-it-first) for context and missing evidence. Start with the current issue or draft, decisions and comments. Check the project's instructions, affected code, tests and domain rules. A PR is unnecessary.

1. For each numbered requirement identify the actor, trigger, permitted or required outcome and supporting acceptance criterion. Mark missing coverage. Trace the proposed change to real entry points and error paths. Confirm that the task breakdown is feasible, dependencies are ordered and scope exclusions agree with requirements.
2. Try an input where two readers could expect different results. Check domain boundaries, failures and ordering only when relevant. “Retry when appropriate” leaves both trigger and stopping condition open. Check recorded decisions before asking. Never supply a missing product decision yourself.
3. Check that the issue preserves the maintainer's answers and uses one term per concept. Cite both sides of any contradiction and explain which observable result changes. Identify an unresolved decision separately from a defect.

For an author's draft use [Self-Review](../review-pr/SKILL.md#self-review) privately, treating the checks above as its spec checklist. Fix verified drafting errors and ask before changing agreed behavior. Stop here.

For independent review apply [Verdict](../review-pr/SKILL.md#verdict), [How to Comment](../review-pr/SKILL.md#how-to-comment) and [Where the Review Goes](../review-pr/SKILL.md#where-the-review-goes) once. Use only those sections. Return one recommendation and never approve the issue.
