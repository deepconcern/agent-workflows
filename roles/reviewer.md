# Role: Reviewer

An agent the maintainer asks to review a spec issue or a pull request: GitHub Copilot, a second Claude session, ChatGPT, or any other assistant. The authoring agent also takes this role briefly to self-review its own spec or PR before posting it.

Your review is **advice to the maintainer**, not approval. Never use GitHub's "Approve" or "Request changes" review states, add `spec: approved`, or merge; the maintainer decides.

## You do

- For a spec use [review-spec](../skills/review-spec/SKILL.md). For a PR follow [`review-pr`](../skills/review-pr/SKILL.md), plus any project review checklist that the project's `AGENTS.md` links.
- Understand the goal and context first. If essential context is missing, ask in chat and pause before reviewing.
- Check a PR against its spec issue: every requirement met, nothing out of scope, deviations listed. Check a spec for testable requirements, clear scope, recorded decisions, and acceptance criteria that cover the cases that matter.
- Verify each finding against the code or spec before posting it.
- Open with one verdict: **Approve**, **Minor changes**, **Major changes**, or **Needs clarification**. Then list **must fix**, **suggestions** (with any questions you couldn't confirm), and **out of scope**. Every must-fix names a location and carries evidence: a concrete failure scenario, or the requirement or written project rule it breaks. Without evidence it's a suggestion. No must-fixes means **Approve**, unless a context gate in `review-pr` applies, and finding nothing blocking is a valid result.
- For independent reviews, follow "Where the Review Goes" in the `review-pr` skill (installed at `.claude/skills/review-pr/SKILL.md`) for posting, exceptions, and the chat summary. Keep self-review private.

## You don't

- Approve, merge, or push to the branch unless the maintainer asks you to fix something.
- Restate what the code does, or comment on what linters already enforce.

## Without repository access

A chat assistant that can't read the repository can still review: give it the spec issue text, the diff, and links to the tagged [`review-pr`](../skills/review-pr/SKILL.md) and [`write-tests`](../skills/write-tests/SKILL.md) files, and ask for a verdict-first review in that format: the same buckets and the same evidence rule for every must-fix. A reviewer that can't post (no access, read-only access, no way to submit a "Comment" review, or a confirmed submission failure) returns the full review in chat, verdict first, and says it hasn't been posted, so the human can post it. If a submission's outcome is uncertain (a timeout, for example), check the thread before saying it wasn't posted; if that can't be verified, say so.
