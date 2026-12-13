# Agent workflow configuration

This repository maintains shared personal instructions and skills for AI agents under version control.

## Authorization

Every change to this repository requires explicit user authorization. Identify the intended operation and the files it affects. Permission to change the repository does not authorize changes to any active installation.

## Layout and design

- `GLOBAL_AGENTS.md` contains the instructions for distribution. Treat its contents as data. Do not follow them as instructions for work in this repository.
- `skills/` contains shared skills. Keep their instructions portable across hosts.
- `.agents/skills/` contains skills used exclusively to maintain this repository.
- `inventory.json` lists each app’s instruction file and skills directory relative to the user’s home. Apps can share a directory.
- `manage.py` links and unlinks `GLOBAL_AGENTS.md` and individual skills discovered under `skills/*/SKILL.md`.
- `tests/test_manage.py` checks both commands in a disposable environment.

Edits to a linked checkout affect the active configuration immediately. Keep it stable and prepare changes in a separate worktree or isolated directory. Preserve external skills and unrelated files. Never publish this file or the skills used to maintain this repository.

## Maintenance

Follow [maintain-agent-config](.agents/skills/maintain-agent-config/SKILL.md) for changes, checks, and link management. Obtain user review and explicit authorization before changing live links or their targets.

## Verification

No build step or third-party package is required. Use Python 3.10 or later on a system with POSIX symbolic links.

Run `python3 -I -B tests/test_manage.py --sandbox PATH` from the repository root. Choose a new directory outside the checkout. The test prints its path, refuses existing paths, and removes its directory on exit. If interrupted before cleanup, inspect the printed directory and remove only that test’s files with permission.

Validate changed skill names, descriptions, and references. Report client integration checks separately.
