---
name: structural-assurance
description: Choose and verify guarantees when designing constraints, modeling state or protocols, preventing defects, or writing and evaluating tests. Apply alongside the relevant repair or design workflow.
---

# Structural assurance

## Identify the invariant

State the requirement, the boundary where it must hold, and a concrete violation. Identify what an observer can verify. A single example can expose a class of failures. Check whether an existing mechanism already covers it.

## Choose an enforcement mechanism

Consider these mechanisms in order. Prefer the smallest effective change the requirements and grant allow. Combine mechanisms when a guarantee crosses boundaries. Preserve all independently required checks.

1. **Types.** Exclude invalid states and operations from the type system. For an ordered interaction, consider a typed protocol. A state-specific type can expose only the next valid operation. Session types can express the permitted sequence of messages between participants.
2. **Design.** Give shared state a clear owner, constrain access through narrow interfaces, and derive synchronized views from one source of truth.
3. **Static enforcement.** Use a compiler check, linter, or automated structural check for constraints that code can enforce. Identify the violation and a concrete correction in the diagnostic.
4. **Behavioral tests.** Check observable results through a supported interface. Assert implementation details only when the requirement specifies them. The check should fail when the contract breaks and pass when an internal refactor preserves the contract.
5. **Documentation.** State criteria that still need judgment. Include a concise example when it helps distinguish a violation from a valid exception.

For example, a retry must leave one saved order. Check the stored result after the retry. The number of calls to a private helper matters only if the requirement constrains it.

## Verify the guarantee

Use a real failure when available. Demonstrate that the mechanism rejects the violation for the intended reason and accepts a valid case. For a type constraint, check that the invalid use fails type checking and the valid use succeeds. Reuse existing evidence when it covers both. Report the boundary tested and what remains unverified.

For a software defect, also follow `fix-bugs`. Do not weaken a required test or waive it because a structural check exists.

## Apply judgment

Ask the user to resolve unsettled requirements, trade-offs, and exceptions under Decisions. Propose changes beyond the current grant before making them. Retire a redundant instruction only after verifying that its requirement is fully enforced and obtaining any required permission. Keep applicable safety warnings and decision criteria.
