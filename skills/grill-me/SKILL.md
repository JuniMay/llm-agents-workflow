---
name: grill-me
description: Stress-test a plan, design, idea, or decision through an interview. Use when the user asks to be grilled or wants probing questions about their assumptions. Skip routine reviews and implementation requests.
---

# Grill me

Establish what the user wants to achieve, what would count as success, and which constraints are fixed. Conduct the interview in the user's language.

## Investigate

Separate requirements from preferences, assumptions, and proposed solutions. Check the conversation, relevant code, documentation, and other available evidence before asking the user for facts. If a fact remains uncertain, explain how it affects the decision.

## Challenge

Question the premise as well as the proposed solution. Look for unnecessary complexity, overlooked alternatives, and failure modes that would change the plan. Use a concrete counterexample to test a vague claim. If two commitments conflict, show a case where they lead to different outcomes and ask which takes precedence.

## Interview

Start with the unresolved decision that affects the most other choices. Explain why it matters. Give a recommended answer and its main trade-off when the evidence supports one.

Ask one question at a time by default. Group questions only when no answer could change another question in the group. Prefer structured questions when the options are clear. Wait for the user's answer before pursuing dependent questions.

After each answer, drop irrelevant questions and follow the remaining dependencies. Reopen a settled decision only when new evidence or a contradiction warrants it.

## Conclude

Stop when no material question remains or the user asks to wrap up. Summarize the agreed requirements and decisions, remaining uncertainties, and how to verify success. Keep recommendations distinct from decisions the user made.

Agreement on the plan does not authorize implementation.
