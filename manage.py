"""Link or unlink instructions and individual skills for the apps in inventory.json."""

import argparse
import json
import os
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"


def skill_name(entry):
    """Read a plain or quoted name from the header, never from the body."""
    with entry.open(encoding="utf-8-sig") as lines:
        if next(lines, "").strip() == "---":
            for line in lines:
                if line.rstrip() in ("---", "..."):
                    break
                if re.match(r"^name\s*:", line):
                    match = re.fullmatch(r"""name\s*:\s*(['"]?)([\w.-]+)\1(?:\s+#.*)?""", line.rstrip())
                    if not match:
                        raise ValueError("Cannot determine the declared skill name")
                    return match[2]
    return entry.parent.name


def targets(action, conflicts):
    apps = json.loads((ROOT / "inventory.json").read_text(encoding="utf-8"))
    home = Path.home().resolve()
    links = {}
    folders = set()
    directories = set()

    def valid_directory(directory):
        if not directory.is_relative_to(home) or ".." in directory.parts:
            conflicts.add(f"Directory outside the home: {directory}")
            return False
        parent = home
        for part in directory.relative_to(home).parts:
            parent /= part
            directories.add(parent)
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                conflicts.add(f"Expected a real directory at {parent} for {directory}")
                return False
        return True

    for app in apps.values():
        policy = home / app["instructions"]
        folder = home / app["skills"]
        if valid_directory(policy.parent):
            links[policy] = ROOT / "GLOBAL_AGENTS.md"
        if valid_directory(folder):
            folders.add(folder)

    if action == "unlink":
        # Include dangling links left by removed or renamed skills.
        for folder in sorted(folders):
            for entry in sorted(folder.glob("*")):
                if entry.is_symlink():
                    links[entry] = SKILLS / entry.name
        return links

    # Only names claimed by this repository can conflict with this installation.
    names = {}
    for base in (SKILLS, *sorted(folders)):
        for entry in sorted(base.glob("*/SKILL.md")):
            if not entry.is_file():
                continue
            if base == SKILLS:
                if entry.resolve() != entry:
                    conflicts.add(f"Redirected skill source: {entry}")
                    continue
                for folder in sorted(folders):
                    path = folder / entry.parent.name
                    previous = links.setdefault(path, entry.parent)
                    if previous != entry.parent:
                        conflicts.add(f"Conflicting sources for {path}: {previous} and {entry.parent}")
            try:
                name = skill_name(entry)
            except (ValueError, OSError) as error:
                conflicts.add(f"{entry}: {error}")
                continue
            if base == SKILLS:
                names.setdefault(name, entry)
            if name in names and names[name] != entry.resolve():
                conflicts.add(f"Skill name '{name}' conflicts: {names[name]} and {entry}")

    for path in directories.intersection(links):
        conflicts.add(f"Cannot link {path} to {links[path]}: this path must be a directory")
    return links


def manage(action):
    changes = {}
    conflicts = set()
    for path, source in targets(action, conflicts).items():
        target = path.readlink() if path.is_symlink() else None
        if action == "unlink":
            if target == source:
                changes[path] = source
        elif not source.exists() or source.resolve() != source:
            conflicts.add(f"Missing or redirected source: {source}")
        elif target != source:
            if os.path.lexists(path):
                found = target or "an existing entry"
                conflicts.add(f"Conflict at {path}: found {found}, expected {source}")
            else:
                changes[path] = source

    if conflicts:
        raise ValueError("No changes made.\n" + "\n".join(sorted(conflicts)))

    for path, source in changes.items():
        if action == "link":
            path.parent.mkdir(parents=True, exist_ok=True)
            path.symlink_to(source)
        else:
            if path.readlink() != source:
                raise ValueError(f"Link changed during uninstall: {path}")
            path.unlink()
        print(f"{action} {path} -> {source}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("link", "unlink"))
    try:
        manage(parser.parse_args().action)
    except (ValueError, OSError, KeyError) as error:
        parser.exit(1, f"{error}\n")
