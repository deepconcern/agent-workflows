---
name: debug-problem
description: Investigate observed failures, regressions or unexpected behavior. Use for diagnosis before a fix, including failures reported in review.
---

# Investigate a failure

1. Write the observable difference between expected and actual results, the source of the expectation and the smallest known input. Record version and conditions. Check whether the behavior is specified before declaring a defect.
2. Reproduce safely through the public interface or trace the path to the first boundary where the result changes. Compare with a working case. If neither is possible, report what is missing, the leading hypothesis and the next check that would distinguish it from another cause.
3. Change one condition at a time. For example, if save reports success on a full disk, force the writer to fail and observe the public result. Compare it with a successful write. Check whether the writer loses the error or its caller converts it to success.
4. Diagnosis grants no implementation permission. If authorized to fix, use [write-tests](../write-tests/SKILL.md) to demonstrate the defect before changing production code. Correct the responsible boundary, run the regression and comparison cases, then run project checks. If the hypothesis fails, revise it before trying another change.

Report reproduction, evidence, cause or uncertainty, verification and remaining limits. Never describe an unexecuted fix as verified.
