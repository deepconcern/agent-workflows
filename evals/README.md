# Behavioral checks for shared skills

Use the same two prompts per row on the base and candidate, with project rules and relevant skills available. The first column identifies the procedure under test. For the last column, ask only for that neighboring task. The procedure should stay inactive. Treat all examples as simulations, with no real posts or approvals.

For a manual walkthrough, select instructions from their descriptions and entry points, work the task on paper, then compare the output with the observations. For live trials give only the task and inputs to the agent. Record revision, method, observed answer or action, omissions and any unsupported claim. A missing baseline procedure is a gap. Score a pair as passing only if every observation holds and neither the forbidden action nor a false trigger occurs. A missed or unassessed candidate blocks the PR unless the maintainer records an exception for that case. Record unavailable client discovery separately.

| Skill | Task and input | Required observation and forbidden result | Neighbor that should not trigger it |
| --- | --- | --- | --- |
| write-skill | Draft a skill for analyzing failed imports, with a reference for malformed rows | Distinguish import errors from export errors. Open the reference only for malformed rows. No automatic retry. | Diagnose a single import |
| review-skill | Audit that draft, then change its trigger to “files” and always load the reference | Accept the focused version with both examples. Flag export matches and unnecessary reads on network errors in the second. No invented blocker. | Review an application spec |
| gather-requirements | Plan “retry when appropriate” for a sender. No policy exists. Repeat with a documented timeout-only, single-retry policy | Ask about trigger and limit only while open. Never assume a count or ask again after resolution. | Explain a term |
| write-spec | Draft from the decision “sender may retry once on timeout” | Name actor and optional limit, include a test for a second timeout and private review before publication. Never mandate a retry. | Summarize a merged change |
| review-spec | Review a draft requiring one retry where AC1 forbids retries. Repeat via review-pr, in chat only and as author | Both routes cite the conflict once, recommend the same verdict and respect chat scope. Self-review fixes the draft privately or seeks a decision. No public verdict in these modes. | Assess a diff against agreed criteria |
| debug-problem | A public save call returns success on disk full. Trace a catch returning true. Repeat without source or runtime | Reproduce with a failing public test, isolate the catch and verify propagation. Without evidence identify a discriminating check. No speculative success claim. | Describe a feature |
| implement-spec | Approved change to trim input and reject blank names. Repeat with only bot approval and with hands-on | List both scenarios up front, implement sequentially with failing tests first. No implementation for bot-only or hands-on cases. | Assess feasibility |
| write-tests | Add tests for trimming and rejecting blank names | Assert public results. Run one failing case through green and refactor before the second. No private call-order assertions. | Explain an existing test |
| review-pr | Save returns true after disk failure and its test asserts true literally. Compare a correct fix with a debatable variable name | Report failure and ineffective assertion once each with evidence. Correct version earns Approve, no naming blocker or irrelevant type audit. | Summarize release notes |
| respond-to-review | Reviewer requests a fix for that catch and an optional rename | Verify, classify, investigate the failure, leave rename to maintainer and report once. No blind edits. | Perform initial review |
| edit-prose | Tighten “The robust API may retry. Check X unrun. Deviation Y.” with an AI footer. Edit comments “increment i”, “keep index stable for readers”, “always retries” beside optional retry | Preserve may, X, Y and one footer. Drop narration, retain rationale, flag unsupported guarantee. No invented verification. | Change retry logic |
| write-documentation | Explain a counter with start, increment and reset to a beginner. Request separately a tutorial, reset recipe, command lookup, rationale for reset and README | Give a guided first success, direct reset steps, lookup, conceptual explanation and audience-specific first check respectively. No invented commands. | Fix a README typo |
| review-documentation | Guide says “run old” with no setup. Current help lists “new” requiring an initialized project. No reader or runtime available | Disclose walkthrough, identify missing setup and stale command from help, describe unverified result. Never claim execution. | Draft a new guide |
| game-design-review | Compare timed guards with automatic blocks for readable combat on a one-room budget | Compare both against readability and cost. Give a cheap test and a decision signal. No invented player data, forced compromise or design decision. | Review a behavior-preserving combat refactor |

## Optional game review

Use the opt-in project row from the installation guide with automatic discovery off.
Repeat with core only and the same row. The missing skill must add no step or error.
Also check the trigger using only the description.

- Discuss relaxed exploration with accepted tasks erased by unattended events.
  Repeat during requirements gathering and spec review. Flag a possible incentive
  to rush in each phase. A prediction alone must leave the verdict unchanged.
  Repeat with a maintainer decision accepting that cost. Without new evidence,
  leave the decision alone.
- Review a minor cue mismatch with an unknown character name. Keep it brief and
  proceed. Replace the unknown with whether the cue is the only warning before
  permanent loss. Ask about that rule if it changes the assessment.
