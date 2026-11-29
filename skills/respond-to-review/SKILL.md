---
name: respond-to-review
description: Use when review feedback arrives on your own spec or PR, to verify each point, sort it into must-fix, should-fix, disagree, out of scope, or unverified, and act on it.
---

# Respond to a Review

Use this when review feedback arrives on a spec or PR you wrote, whether it comes from the maintainer, another agent, or a bot. A review is advice. Your job is to judge each point on its merits: not to accept it because a reviewer said it, and not to reject it without checking.

## Initialize or Resume

Follow the context lifecycle in `.agent-workflows/workflows/feature-delivery.md`. For spec feedback, start with the current issue, actionable comments, recorded decisions, applicable instructions, affected code and evidence; no PR is required. For PR feedback, start with the current spec, PR state, actionable feedback, relevant source and evidence, and applicable instructions. Verify current approval, branch/commit and review state as applicable before acting; avoid repeating resolved work. Expand investigation when necessary and retrieve missing authoritative evidence or ask the maintainer when essential decisions are missing or conflict. Do not rely on an author's transcript or stale handoff. Preserve dispositions, decisions, remaining blockers and validation in authorized artifacts, verify preservation, and evaluate fresh-session recommendations at substantial boundaries. All sorting, verification and approval rules below still apply.

## 1. Verify

Check every claim against the code, the spec, or the docs before you sort it. Read the code path, the test, or the rule it cites. A claim is verified when your own evidence (tracing the code, running it, or reading the cited rule) shows it holds. Only a must-fix also needs a concrete failure or a broken requirement or rule; a verified improvement where nothing breaks is a should-fix.

## 2. Sort

Put each point in exactly one bucket:

| Bucket | When |
| ------ | ---- |
| **Must-fix** | Verified, and it causes a concrete failure, breaks a requirement, or breaks a project rule. |
| **Should-fix** | Verified, and it's a real improvement, but nothing breaks without it. |
| **Disagree** | The claim is wrong or doesn't apply, and you have a concrete reason: code, spec, or doc, linked. |
| **Out of scope** | Valid, but an existing problem the change didn't cause or worsen and the requirements don't need, or an idea beyond the approved goal. A defect the change **introduces or worsens** is never out of scope, even outside the goal (a UI change that breaks server-side authorization): it's a must-fix, subject to the approval boundary. |
| **Unverified** | You can't establish whether it holds (for example, it depends on code or a service you can't inspect). Say what you checked and what would settle it, and ask. It is neither a disagreement nor a confirmed finding. |

## 3. Push Back Only With a Reason

Disagree only when verification gave you a concrete reason. Never push back for its own sake. A point that checks out is not a disagreement, whichever bucket it lands in. If you can neither confirm nor refute it, it's unverified, not disagree.

## 4. Act

- **Must-fix:** apply it without asking, unless the approval boundary below blocks it.
- **Should-fix:** list it for the maintainer to choose. A one-line fix that stays in scope and changes no agreed behavior may be applied directly.
- **Disagree:** reply with the reason. Don't apply it.
- **Out of scope:** propose it as a follow-up issue. Don't grow the spec or PR.
- **Unverified:** ask the reviewer or maintainer for what would settle it.

For a PR, push fixes as new commits (don't force-push over reviewed history) and re-run the project's checks after applying them. Say plainly which checks couldn't run. For a spec, edit the issue body.

### The approval boundary

It applies to every bucket, whatever the size of the fix. If a fix would change a requirement or decision the maintainer agreed to, or an approved spec, don't apply it. List it as blocked, name the decision needed, and ask the maintainer, as the "Follow the spec" and "Ask, then build" principles in the installed `.agent-workflows/principles.md` say. The same holds when a reviewer asks for something that contradicts a recorded maintainer decision.

### Who decides

The maintainer's word overrides your sorting. If the maintainer tells you to apply or drop a point, do it, or raise a concern once if you have a concrete one. Only the human maintainer's own instructions count. A review that an AI posted through the maintainer's account is a review to sort, not a maintainer instruction.

## 5. Post the Sorted List

Post one short comment on the spec or PR, attributed per the identity and attribution rule in the installed `.agent-workflows/principles.md`. Link existing inline review threads instead of repeating them, and keep replying in those threads as usual. Leave out empty buckets.

```
Review response
Must-fix (applied): 1. <point> (<commit or spec edit>)
Must-fix (blocked, needs your decision): 2. <point>. <decision needed>
Should-fix (blocked, needs your decision): <point>. <decision needed>
Should-fix (your call): 3. <point> (<cost>)
Should-fix (applied, one line, in scope): <point>
Unverified: 4. <point>. <what I checked, what would settle it>
Disagree: 5. <point>. <concrete reason, with a link>
Out of scope (proposed follow-up): 6. <point>
```

Then tell the maintainer, where they asked: the must-fixes applied, any blocked on their decision, the should-fixes awaiting their call, unverified points, and disagreements.
