---
name: review-pr
description: Use when asked to review a pull request or a spec issue (as Copilot, another agent, or a chat assistant), or to self-review your own spec or PR before posting it.
---

# Review a Spec or Pull Request

The maintainer approves every spec and merges every PR. A review is **advice to the maintainer**, never approval: don't use GitHub's "Approve" or "Request changes" review states, don't add `spec: approved`, and don't merge.

For a specification, delegate once to [review-spec](../review-spec/SKILL.md) and stop. The sections below also serve as shared policy when linked directly.

## Understand It First

Before you review, work out what you're reviewing and why:

- **The goal.** What the spec or PR is meant to achieve, and for whom.
- **The context.** The linked spec (`Closes #N`), related issues and PRs, and the conventions in the project's `AGENTS.md` files that apply.

Follow the Context Lifecycle section of `.agent-workflows/workflows/feature-delivery.md`, especially the independent review rows. For a spec, start with the issue and its comments; no PR is required. Verify findings against primary evidence, not the author's transcript.

A simple, self-explanatory change needs no questions. If **essential context is missing** (the goal is unclear, a linked spec doesn't exist, you can't tell what "done" means), ask the human in chat and pause. Don't post anything on the item until you can assess it.

## What to Check

### For a PR

1. **It does what the spec says.** Open the linked issue (`Closes #N`). Every requirement and acceptance criterion is met, nothing out of scope slipped in, and deviations are listed in the PR description.
2. **The project's own checklist.** If the project's `AGENTS.md` links a review checklist (domain rules, where logic must live, migrations), go through it.
3. **Rules are enforced where they must be.** Validation that protects data lives on the server, not only in the UI. The UI may validate too, for a better experience.
4. **Generated code was regenerated, not hand-edited.** A change to a schema or query comes with matching regenerated output.
5. **Data changes are safe.** A migration already merged was not edited; new schema changes are in a new migration that can be rolled back.
6. **Tests cover the new behavior** (see [`write-tests`](../write-tests/SKILL.md)). Each acceptance criterion has a test, each test would fail if its behavior broke, none assumes what the spec doesn't say, and no test was skipped, disabled, or loosened.
7. **Conventions are followed**, as written in the project's `AGENTS.md` files.
8. **Security.** Inputs are validated server-side, ownership is enforced on the server rather than by hiding UI, no secrets or private details are committed, and user text (including anything sent to a model) is treated as untrusted.

### Focused checks

After the baseline checks, trace each criterion to code and a test. Choose extra checks from the changed lines.

- On error paths trace a failed operation through its caller to the observable result. Check whether a fallback hides failure.
- For changed tests imagine the defect restored. A literal true assertion still passes. Name the public result that the assertion must distinguish.
- For new types try constructing an invalid state through a public constructor or deserializer.
- For changed comments compare the stated guarantee with branches that could invalidate it.
- For extra indirection identify a concrete maintenance cost before recommending simplification.

Combine repeated reports of the same cause. Keep distinct failures visible. Skip unrelated passes.

### For a spec

Use the [spec checklist](../review-spec/SKILL.md) in the original review mode. During Self-Review step 4 apply only its numbered checks. Do not restart dispatch or post a second verdict.

## Verdict

Open every review with exactly one verdict, on the first line:

| Verdict | Means |
| ------- | ----- |
| **Approve** | No must-fixes. You recommend the maintainer approve or merge it. Suggestions, questions, and out-of-scope notes may still be listed. |
| **Minor changes** | At least one must-fix; all are small and clear. No further design discussion needed. |
| **Major changes** | At least one must-fix, and something significant is wrong or missing and needs rework. |
| **Needs clarification** | You understand the item, but an unresolved decision prevents a recommendation. |

The verdict is a recommendation; only the maintainer approves. Use **Needs clarification** when you have enough context to assess the item but an open decision blocks your call: post the review and name the decision the maintainer needs to make. If you can't assess the item at all, don't post a verdict; ask in chat and pause (see [Understand It First](#understand-it-first)).

Pick the verdict in this order:

1. Essential context missing → ask in chat and pause. Post nothing.
2. An unresolved decision prevents a recommendation → **Needs clarification**, naming the decision.
3. Otherwise the verdict follows the [must-fix list](#how-to-comment): none → **Approve**; at least one → **Minor changes** or **Major changes**.

Finding nothing blocking is a valid result. Don't invent findings, or move a suggestion up to must fix, to have something to report.

## How to Comment

- Attribute AI-authored review bodies, inline comments, and replies posted through a human account, following the identity and attribution rule in the installed `.agent-workflows/principles.md`. Each standalone comment should clearly identify the AI author; reuse an adequate existing attribution instead of adding a duplicate.
- Point to a file and line (or a spec section), say what's wrong and why it matters. Suggest a fix when it's small.
- **Verify before posting.** Check each finding against the code or spec: read the code path, the test, or the cited rule. A finding you can't confirm goes under **Questions** (non-blocking), with what would settle it, unless its answer is essential to your recommendation (then use **Needs clarification**).
- Sort findings into three buckets:
  - **Must fix**: blocking. Each one names a location and carries evidence: either a **concrete failure** (the input or state, and the wrong outcome it leads to: a crash, a wrong result, data loss, a security hole, a required case that doesn't work), or the **specific requirement, acceptance criterion, or written project rule** it breaks, linked, with how it's broken. A failure can come from tracing the code or the spec; it doesn't need a running reproducer. Say what limits your evidence has (for example, "traced, not run"). **No evidence, no must-fix:** without it, the finding is a suggestion, however strongly you feel.
  - **Suggestions**: non-blocking improvements: style, naming, optional refactors, craftsmanship that breaks no written convention. **Questions** go in a subsection here.
  - **Out of scope**: an existing problem the change didn't cause or worsen and the requirements don't need, or an idea beyond the item's goal. A follow-up candidate, never blocking. A defect the change **introduces or worsens** is not out of scope, even outside the item's goal (a UI change that exposes another user's data through a changed endpoint breaks the Security check): it's a must-fix. So are scope violations and missing required tests, with the spec or project rule as the evidence.
- Don't restate what the code does, and don't comment on what the linters already enforce.
- After the verdict, give a one-line reason, then the must fixes, the suggestions (with questions), and anything out of scope. Leave out empty sections. For example:

  ```
  Must fix
  1. <file:line or spec section>: <what's wrong>.
     Failure: given <input/state>, <what happens> instead of <expected>.
     (or) Breaks: <requirement / criterion / rule, linked>, because <how>.
     Evidence: <traced / ran / limits>
  Suggestions
  - <file:line>: <improvement>
  Questions
  - <what I couldn't confirm, and what would settle it>
  Out of scope
  - <note> (follow-up candidate)
  ```

Use [edit-prose](../edit-prose/SKILL.md) on the review draft without changing evidence or verdict.

## Where the Review Goes

When the maintainer asks for an independent review of an identified spec issue or PR, that request authorizes posting advisory findings on that item. The shared workflow requires no separate confirmation. This permission covers only the review and grants no tool access or authority to implement changes, publish elsewhere, or disclose private information.

If the maintainer asks for the review in chat only, or project rules prohibit posting, return the full review in chat. Follow applicable platform and operator permissions. If they require confirmation, obtain it before posting. If they prohibit posting or confirmation cannot be obtained, use the chat fallback below.

Once you have enough context, the review is complete, and posting is permitted, do both of the following even if there are no blocking findings:

1. **Post it on the item itself**: a "Comment" review on a PR (inline comments where they help), or an issue comment on a spec.
2. **Summarize it to the human** in the conversation where they asked: the verdict, the must-fix items, and a link to the posted review.

If you can't post (no repository access, read-only access, no way to leave a PR "Comment" review, or a confirmed submission failure), give the human the full review text in chat, verdict first, and say plainly that it has not been posted. If a submission's outcome is uncertain (a timeout, for example), check the thread when you can before saying it wasn't posted; if you can't verify it, say that in chat.

**Self-review is the exception.** When you review your own spec or PR, fix what you find and don't post a verdict comment (see [Self-Review](#self-review)).

## Self-Review

The author runs this on its own work before posting it: on a spec draft before publishing the issue ([`write-spec`](../write-spec/SKILL.md)), and on a branch before opening the PR ([`implement-spec`](../implement-spec/SKILL.md)). The aim is to find what a reviewer would find, first.

1. **Trace each requirement.** For every numbered requirement, follow it through the code it touches: call sites, data flow, error paths, and existing tests. Confirm the design (for a spec) or the diff (for a PR) handles it. For a spec, read the current code, not just the signatures and data shapes.
2. **Trim scope creep, not agreed decisions.** Cut design elements, changes, or requirements you added yourself that the goal doesn't need, and move them to Out of Scope or a proposed follow-up. Never cut a requirement or decision the maintainer agreed to (in the requirements conversation or the approved spec) without asking. If it looks unnecessary, ask.
3. **Check the craftsmanship.** Does it follow the project's existing patterns? Is it clear to the next reader? Does it add an anti-pattern or needless complexity? Keep these questions in mind while writing, not only at the end.
4. **Run the rest of this checklist** ([What to Check](#what-to-check)) for the item type.
5. **Fix what you find.** Don't post a verdict. For a PR, re-run the project's checks after any fix.

When review feedback arrives later, handle it with [`respond-to-review`](../respond-to-review/SKILL.md).
