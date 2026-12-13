---
name: maintain-project-docs
description: Write or update project documentation, including project AGENTS.md files and documentation affected by code changes. Apply to documentation in scope, including examples and instructions for contributors.
---

# Maintain project documentation

Identify the affected instructions, examples, and specifications. Merge changes where readers already look for the information. Resolve contradictions and remove obsolete material. Keep each document self-contained within its topic. Distinguish implemented behavior from planned requirements.

Describe the current design and implementation directly. Keep current limitations and safety warnings. Do not include conversation history, commit hashes, or file hashes.

## Design and implementation rationale

In documentation, omit references to rejected or superseded designs and implementations, including statements about their absence, unless the user explicitly requests or permits their inclusion as rationale.

When the task calls for a decision record, give the problem, context, alternatives, decision, reasons, trade-offs, and consequences in a separate section. Use available evidence to establish the reasons. Ask the user only if an essential reason is still unknown. Do not invent motives for earlier decisions.

## Project instructions

Obtain explicit authorization for every change to a project instruction file. Check that the user’s instruction or approved proposal names each affected file and the operation on it. Permission to change a containing directory is insufficient.

Keep a new project `AGENTS.md` concise and portable across machines and agent tools. Include build and test commands, a brief module overview, and links to requirements and design documents. Link to detailed policies and specifications instead of copying them. Do not include per-task model choices, reasoning settings, single-tool instructions, session coordination, or progress notes.

Check commands and links against the files they describe. Report which commands were inspected and which were actually run. If the project lacks a required reference, identify the gap and follow the suspension rule for the affected step.
