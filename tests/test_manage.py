"""Exercise link and unlink in a new directory supplied by the caller."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys


def check(root):
    repo, home = root / "repo", root / "home"
    repo.mkdir()
    home.mkdir()
    script = repo / "manage.py"
    shutil.copyfile(Path(__file__).resolve().parents[1] / "manage.py", script)
    policy = repo / "GLOBAL_AGENTS.md"
    policy.write_text("Example instructions\n")
    apps = {
        "first": {"instructions": "first/AGENTS.md", "skills": "shared/skills"},
        "second": {"instructions": "second/RULES.md", "skills": "shared/skills"},
    }
    inventory = repo / "inventory.json"

    def snapshot():
        state = {}
        for path in root.rglob("*"):
            info = path.lstat()
            data = path.readlink() if path.is_symlink() else None
            if data is None and path.is_file():
                data = path.read_bytes()
            state[path] = (info.st_ino, info.st_mtime_ns, data)
        return state

    def run(action, *conflicts):
        if conflicts:
            before = snapshot()
        result = subprocess.run(
            [sys.executable, "-I", "-B", script, action], cwd=repo,
            env={"HOME": str(home), "TMPDIR": str(root)}, capture_output=True, text=True,
        )
        assert result.returncode == (1 if conflicts else 0), (result.stdout, result.stderr)
        if conflicts:
            assert snapshot() == before, "Conflict changed the sandbox"
            assert not result.stdout and "No changes made" in result.stderr
            for detail in conflicts:
                assert str(detail) in result.stderr, result.stderr

    def skill(name, declared=None):
        folder = repo / "skills" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {declared or name}\n---\n")
        return folder

    shared = home / "shared/skills"
    external = shared / "z-external/SKILL.md"
    external.parent.mkdir(parents=True)
    original = '---\nname: "duplicate"\n---\nKeep me'
    external.write_text(original)
    first = skill("one", "duplicate")
    nested = dict(apps, second=dict(apps["second"], skills="shared/skills/one"))
    inventory.write_text(json.dumps(nested))
    run("link", "duplicate", external, first / "SKILL.md", shared / "one")
    inventory.write_text(json.dumps(apps))
    run("link", "duplicate", external, first / "SKILL.md")
    (first / "SKILL.md").write_text("---\nname: one\n---\n")

    (home / "blocked").write_text("A file in place of a parent directory")
    extra = {"instructions": "shared/skills/one", "skills": "blocked/nested"}
    inventory.write_text(json.dumps(dict(apps, extra=extra)))
    run("link", shared / "one", first, policy, home / "blocked")
    inventory.write_text(json.dumps(apps))
    run("link")
    run("link")
    for app in apps.values():
        assert (home / app["instructions"]).readlink() == policy
    assert (shared / "one").readlink() == first
    assert not shared.is_symlink()

    second = skill("two", "one")
    run("link", first / "SKILL.md", second / "SKILL.md")
    (second / "SKILL.md").write_text("---\nname: two\n---\n")
    conflict = skill("z-external")
    run("link", external.parent, conflict)
    conflict.rename(repo / "excluded")
    run("link")
    assert (shared / "two").readlink() == second
    first.rename(repo / "removed")  # Leave a dangling managed link.
    run("unlink")
    for app in apps.values():
        assert not (home / app["instructions"]).is_symlink()
    assert list(shared.iterdir()) == [external.parent]
    assert external.read_text() == original
    assert policy.is_file() and (second / "SKILL.md").is_file()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sandbox", type=Path, required=True, help="new test directory")
    sandbox = parser.parse_args().sandbox.absolute()
    sandbox.mkdir(mode=0o700)  # Refuse existing paths before registering cleanup.
    try:
        print(f"Test directory: {sandbox}", flush=True)
        check(sandbox.resolve(strict=True))
    finally:
        shutil.rmtree(sandbox)
        print(f"Removed test directory: {sandbox}")
    print("Link and unlink checks passed.")
