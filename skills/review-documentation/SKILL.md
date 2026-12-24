---
name: review-documentation
description: Check a user guide or README for missing context and technical accuracy. Use for reader testing and verification of documented procedures.
---

# Verify user documentation

Define a reader goal and a recognizable success condition. Keep two evidence records.

1. **Comprehension.** Give an available independent reader only the task, document and public prerequisites. Ask them to show where they would start, what result they expect and how they would recover. Record the first unsupported step or assumption. If no reader is available, walk the document alone without filling gaps from source or chat. Disclose that limitation.
2. **Product behavior.** Compare names, paths, defaults and commands with the target version's help, source and tests. If authorized and safe, follow the procedure in a disposable environment starting from the documented prerequisites. Check actual output against the promised result. Stop before any unauthorized side effect.

For example, if help lists a renamed command requiring initialization, identify both the stale invocation and the missing setup. Reading help alone leaves execution unverified.

Report each gap with location, reader impact, evidence and smallest correction. Label evidence as read, traced or executed. Include version, access limits and what would close each gap. Recheck revised steps when possible. Return findings to the caller. For PRs use the existing review policy once.
