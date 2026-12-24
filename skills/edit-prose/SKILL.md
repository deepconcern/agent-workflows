---
name: edit-prose
description: Edit engineering text in comments, requirements, PR summaries or review feedback for precision and readability. Leave implementation changes to the owning task.
---

# Edit engineering prose

Read the draft, intended reader, project terminology and relevant evidence. Identify the claim before shortening it. If the evidence is missing, retain the qualification or flag the question.

1. Preserve identifiers, literal commands, actor, conditions, limits and words of obligation. Split independent actions. Ask about missing decisions instead of inventing them. For ambiguous wording or conflicting claims consult [worked examples](references/examples.md).
2. Remove unsupported praise, repeated context and code narration. Retain useful rationale and trade-offs. Check guarantees against branches and error paths. Flag a false comment with the conflicting path. Keep public contracts, error cases and required documentation.
3. Lead PR summaries with observable behavior. Explain why a decision matters, any deviation and exactly which checks ran. In reviews preserve the first-line verdict, evidence, severity and unresolved questions.
4. Compare the edited version with the original for meaning and uncertainty. Keep required headings, checkboxes, links and a single adequate attribution per artifact under the project's principles. Preserve the author's voice. Never invent authorship.

Return the edited passage and consequential unresolved questions to the calling procedure. It controls publication.
