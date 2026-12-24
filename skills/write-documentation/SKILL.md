---
name: write-documentation
description: Create or substantially revise a README, tutorial, how-to guide, reference or explanation for software users. Leave incidental typo fixes local.
---

# Write for the reader's task

Identify the audience, starting state, intended result and product version from the request and project. Inspect the actual interface, examples and tests. Ask if missing information changes the instructions. Keep small edits local.

Choose a structure for each reader need:

| Reader question | Structure | Counter example |
| --- | --- | --- |
| How can I learn this? | Tutorial. Guide one safe exercise from setup to a visible result, with checkpoints and cleanup. | Start at zero, increment once and check for one. |
| How do I finish a task? | How-to. State prerequisites, shortest working path, expected result and recovery. | Reset a known counter and verify zero. |
| What options exist? | Reference. Make names, inputs, defaults, effects and errors easy to look up. | List each operation and its effect. |
| Why does this work this way? | Explanation. Connect the model, constraints and trade-offs to an example. Mark inferred rationale. | Explain why starting over needs a known value. |

For a README, name the primary audience and what they can achieve. Give prerequisites, a minimal supported example and a visible success check. Link to deeper material and include common setup failures where evidence supports them. Avoid a full manual on the landing page.

Use exact labels and commands. Surface irreversible effects before the action. For procedural docs separate prerequisites, steps and verification. Return the draft with unresolved claims identified and use [review-documentation](../review-documentation/SKILL.md) before claiming it works.
