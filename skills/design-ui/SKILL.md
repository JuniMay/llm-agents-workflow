---
name: design-ui
description: Design, implement, or review user interfaces, including graphical interfaces, text-based user interfaces, and interactive command lines. Exclude programming interfaces, protocol design, and machine-readable formats.
---

# Design user interfaces

Apply these rules to the controls, displays, prompts, and recovery steps a person uses.

- Show only elements that help the person using the interface understand the current state or take an action.
- Use standard controls, layout, spacing, alignment, and contrast.
- Provide labels, accessible names, units, and recovery instructions where the person needs them.
- Give each independent state value its own component or aligned field. Do not join independent values into a delimiter-separated status string. For example, give progress and remaining time separate labels.
- Show active, disabled, loading, and error states on the affected component, and recovery information next to the failure it addresses.
- Preserve the specified syntax of commands, paths, literal values, and machine-readable output.

When checking a change, use the affected interface and exercise the states the change can reach within the grant. Check that the user can identify the current state, choose an available action, and recover from an error. Distinguish what you observed from what you inferred from code or a mockup.
