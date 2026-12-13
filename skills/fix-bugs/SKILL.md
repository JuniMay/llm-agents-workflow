---
name: fix-bugs
description: Fix a defect in software behavior using a reproduction, a failing regression test, and verification at the original entry point. Exclude investigation-only requests and defects confined to tests or test infrastructure.
---

# Fix a software defect

Use these steps for defects in applications, libraries, scripts, services, or tools. Follow them in order. The agent may propose steps 1–3 first and the fix separately. Stay within the user's grant at each step.

1. Reproduce the smallest failing case. Use the command, screen, or application programming interface (API) people use when the defect appears there. Record the input, expected outcome, and actual outcome.
2. Turn that case into a regression test. Derive the expected result from the requirement. Check the outward result, such as a returned error, a saved value read back, or the number of externally visible effects. Assert an implementation detail only when it is itself required.
3. Run the new test on the unfixed code. Confirm that the reported defect causes the failure. A passing test, broken setup, unrelated error, or faulty assertion leaves this step incomplete. Correct the check or reproduction and repeat this step before changing the affected implementation.
4. Trace the failure to its cause and implement the smallest supported fix. If several failed fixes rely on the same assumption, test that assumption before relying on it again.
5. Rerun the same regression test. Repeat the original reproduction through the same entry point with the same relevant inputs. Confirm that the test passes and the expected behavior appears.
6. Run the relevant existing tests. Fix failures the change caused. Report unrelated failures.
7. Keep the regression test and preserve the strength of its assertions.

## If verification is blocked

Suspend the affected step. Explain the obstacle and propose the closest reliable check. State what it would establish and what would remain unverified. Obtain permission for the revised approach before changing the affected implementation or continuing under it. Cost or difficulty alone grants no exception.

Report the before and after evidence separately for the regression test and the original reproduction. Identify the state each check ran on and any missing evidence.
