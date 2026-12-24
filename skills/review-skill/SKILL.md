---
name: review-skill
description: Assess the routing, portability and results of a skill definition or revision. Use review-spec for feature proposals.
---

# Review a skill

Read the candidate, its callers, project rules and paired cases. If an example is missing, state the input and expected result needed to evaluate it.

- With only names and descriptions, choose a procedure for each prompt. Name any near miss that would match by mistake. Check that the folder, name and description agree.
- Follow the chosen path using only the stated inputs. Identify the first missing instruction or broken link. For each unconditional reference, identify which decision needs it and propose a narrower condition. Check that failure and recovery preserve approval, ownership and attribution.
- Before pruning a line, replay a normal case and a counterexample where that line could change behavior. In particular, try bot approval and missing evidence. Preserve effective safeguards and keep shared rules in one place.
- Compare base and candidate with identical prompts. Record actual outputs, method, expected observations, forbidden outcomes and gaps separately. A manual trace cannot prove live client routing. Report a clean result when the evidence supports it.

For example, “files” also selects an importer for an export question. Narrow it to failed imports and check both prompts. If the trigger is already specific and both cases pass, leave it alone.

Return findings tied to examples. During a PR review feed them into the existing review once. This procedure doesn't authorize posting.
