# Feature Delivery

How every feature, enhancement, bug fix, or roadmap milestone gets built. The maintainer stays in control of what gets built, and agents do the legwork. The project's `AGENTS.md` names the maintainer and fills in the settings this page refers to (labels, check command, spec template, domain docs).

## The Lifecycle

```
1. Gather requirements → 2. Write spec (issue) → 3. Maintainer approves → 4. Implement, tests first → 5. PR → 6. Maintainer reviews and merges
```

| Step | Who | Output | Skill |
| ---- | --- | ------ | ----- |
| 1. Gather requirements | Agent asks, maintainer answers | Questions and a summary of understanding, in chat | [`gather-requirements`](../skills/gather-requirements/SKILL.md) |
| 2. Write spec | Agent | A self-reviewed issue labeled `spec: draft` | [`write-spec`](../skills/write-spec/SKILL.md) |
| 3. Approve | **Maintainer only**, optionally helped by review agents | The label changes to `spec: approved`, or the maintainer comments "approved" | [`review-spec`](../skills/review-spec/SKILL.md), [`respond-to-review`](../skills/respond-to-review/SKILL.md) (for the author to handle that review) |
| 4. Implement | One or more agents | Branch(es) with tests and commits | [`implement-spec`](../skills/implement-spec/SKILL.md), [`write-tests`](../skills/write-tests/SKILL.md) |
| 5. Open PR | Agent | A PR that closes the spec issue, assigned to the maintainer | [`implement-spec`](../skills/implement-spec/SKILL.md) |
| 6. Review and merge | Maintainer, optionally helped by review agents | The merged PR | [`review-pr`](../skills/review-pr/SKILL.md), [`respond-to-review`](../skills/respond-to-review/SKILL.md) (for the author) |

For reusable procedures pair [write-skill](../skills/write-skill/SKILL.md) with [review-skill](../skills/review-skill/SKILL.md). For user guides pair [write-documentation](../skills/write-documentation/SKILL.md) with [review-documentation](../skills/review-documentation/SKILL.md). These activities stay within the current phase and its permissions.

### Why a spec issue

The spec lives in the issue tracker, not in a chat log, so the decisions and their reasons outlast any one conversation and any one agent. Its acceptance criteria are written as Given/When/Then scenarios, and each becomes a test. Reviewing them is how the maintainer decides which cases get tested before any code exists.

### Splitting the work

A spec too big for one agent is split into sub-issues, each small enough for one agent on one branch, and sliced so no two agents edit the same files. The parent issue stays the spec of record. One agent coordinates: it splits the work, merges the branches, runs the checks, and opens the single PR. Where one slice depends on another (an API schema before the frontend that consumes it), sequence them.

## Context Lifecycle

A context boundary is a point where the next phase can reconstruct its necessary inputs without the original conversation. Evaluate boundaries when a self-reviewed spec is published, approval moves a spec into implementation, an independent slice completes, a self-reviewed PR is published, external review feedback arrives, work changes to an unrelated task, or a session is interrupted or transferred.

At substantial boundaries, evaluate whether earlier history remains useful. If a fresh session would help, first verify that the next phase's inputs are recoverable. Then recommend one with a short continuation prompt naming the artifact and skill. State any outstanding approval or decision prerequisite. For example: "Once the maintainer approves spec #42, implement it using the project's AGENTS.md and implement-spec skill." Or: "Address outstanding feedback on PR #43 using respond-to-review; verify each finding against the current implementation and linked spec." Small or context-dependent tasks may continue without a reset or redundant handoff. Compaction is optional after preservation; no token telemetry, numerical budget, automatic session management or provider-specific capability is required. Do not claim to have reset a session merely because you recommended it.

### Phase-specific context

| Phase | Initial context |
| --- | --- |
| Requirements | Applicable project instructions, maintainer request, relevant existing behavior and documentation; transferred requirements summary if resuming. |
| Specification | Agreed requirements and decisions, affected code, applicable domain docs and project instructions. |
| Implementation | Verified approved spec, applicable project instructions, relevant source and tests. |
| Independent spec review | Current issue, relevant comments and decisions, project instructions, affected code and domain docs. |
| Spec review response | Current issue, actionable review comments, recorded decisions, applicable instructions, affected code and evidence. |
| Independent PR review | Linked spec, current PR diff, relevant source and tests, project rules. |
| PR review response | Current spec, PR state, actionable feedback, applicable instructions, relevant source and evidence. |

These are starting points, not limits. Read all applicable project and per-package instructions. Expand investigation for correctness, security, domain rules and cross-cutting behavior. Retrieve material prior decisions and rejected alternatives.

Prefer targeted searches, file sections, diffs and log excerpts, including the relevant sections of this workflow. Load only applicable skills. Reuse verified results while current; reverify when state changes or evidence is insufficient. Summaries never replace required primary evidence. Reviewers do not need the author's conversation history by default.

### Preserve and verify state

Before stopping, transferring work or discarding context, preserve the material decisions, constraints, progress, validation results and unresolved blockers needed to resume. Use existing authorized artifacts:

- Spec issues record requirements, acceptance criteria, agreed decisions, rationale and open questions.
- Branches and commits preserve implementation progress.
- PRs record implementation summaries, deviations, validation results and outstanding limitations.
- Review threads and response comments record findings, dispositions and decisions.
- Project docs record durable conventions and domain knowledge.

Reference adequate existing records rather than duplicate them. Once an authorized artifact exists, record material decisions and constraints there, not solely in chat. If records are insufficient, provide a concise handoff covering:

- Task and phase; issue/PR and branch/commit as applicable.
- Completed and remaining work.
- Unresolved decisions and blockers.
- Validation results and checks that could not run.

Use the relevant existing artifact when persistent storage is necessary and publication is authorized. Follow the [attribution rule](../principles.md). Never publish full transcripts, hidden reasoning, credentials or unrelated private information. No redundant comments or mandatory standalone handoff files.

Before a spec exists, use a portable chat summary of the goal, current understanding, maintainer answers and rationale, constraints, unresolved questions and relevant references. If interrupted, provide that summary with a continuation prompt; do not assume another session can see the chat. The maintainer may copy it, but need not create an artifact. Do not create issues, edit files or implement during requirements gathering. If the necessary summary cannot be made available to the next session, do not recommend discarding context. Carry agreed decisions into the spec through write-spec once requirements are settled.

Verify successful writes and recoverability before recommending discarding context. Follow [cloud-session guidance](../stacks/cloud-sessions.md) for authorized task changes only: never commit unrelated user changes, push to the default branch, expose secrets or rewrite reviewed history. An authorized local working tree may suffice if accessible to the next session. If preservation or recovery is blocked, identify what is at risk and keep the current session recoverable; do not recommend discarding it.

### Resume

1. Read applicable project instructions and identify the assigned phase.
2. Retrieve the current authoritative spec, PR or relevant artifact; before a spec exists, start from the transferred requirements summary.
3. Verify approval and the current branch/commit, as applicable. Check unresolved decisions and review state.
4. Retrieve additional context needed for correctness.
5. Continue from current state without unnecessarily repeating completed work or replacing an existing recoverable branch. Before a spec exists, continue gathering unresolved requirements rather than inventing a spec or requiring a PR.

A handoff is a navigation aid, not authority. Current artifacts take precedence over stale summaries, subject to maintainer authority and approved-spec constraints. If artifacts conflict with an approved decision, stop and ask under the existing rules. Retrieve missing essential context from authoritative sources or ask the maintainer; do not guess or redo requirements gathering solely because the original conversation is unavailable.

All existing approval, scope, test-first, self-review, attribution, security, review-response and merge rules remain in force, including explicit project overrides.

### Multi-agent slices

When a worker stops mid-slice, preserve authorized changes and progress against the assigned sub-issue and recoverable branch, with remaining work, dependencies, blockers and validation as needed. The coordinator or authorized replacement resumes from the current parent spec, assigned sub-issue and branch state, verifying dependencies and ownership before acting. Do not repeat completed work, edit another worker's files or bypass the coordinator's integration, check and single-PR responsibilities.

## Hands-on Mode (`hands-on` label)

When an issue carries the `hands-on` label, the maintainer writes the implementation, usually to learn something. The agent still gathers requirements and writes the spec. It may then write tests that define "done" (failing until the maintainer implements), scaffolding the maintainer asks for, and a short implementation guide: files to touch, patterns to follow, and concepts worth learning. It does not write the implementation unless the maintainer explicitly asks, and reviews the maintainer's PR when asked.

Agents make authorized supporting work independently resumable without transferring implementation authority. For agent-to-maintainer handoff, point to the spec, tests (including expected failures), requested scaffolding, implementation guidance and remaining work as applicable; preserve authorized supporting changes and report blockers. An agent-to-agent resumption verifies current state and the hands-on restriction and resumes only authorized support. When the maintainer returns work to an agent, inspect their current implementation and relevant artifacts and provide requested assistance or review; do not demand a structured human handoff. Do not take over implementation unless explicitly asked under the existing hands-on rule. The maintainer is not subject to agent handoff requirements.

## Labels

| Label | Meaning |
| ----- | ------- |
| `spec: draft` | A spec under discussion. Not ready for implementation. |
| `spec: approved` | The maintainer approved the spec. Agents may implement it. |
| `hands-on` | The maintainer implements; agents write the spec, tests, and guidance only. |

Projects may add their own (for example `milestone: N`) in their `AGENTS.md`.

## What Skips the Lifecycle

Small, explicit requests from the maintainer (a rename, a typo, a one-line fix they've described) go straight to a branch and PR. The PR is still the maintainer's to merge. Apply the same preservation and resumption safeguards, without requiring a reset or redundant artifact when the current context remains useful.
