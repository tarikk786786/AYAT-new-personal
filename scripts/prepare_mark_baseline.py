"""Prepare a pinned, temporary Mark-LVIII source worktree; never execute upstream code."""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys

UPSTREAM = "https://github.com/FatihMakes/Mark-LVIII.git"
REVISION = "87ae1c6c50acbbee19020fe646b0f04512a70635"
BRANCH = "migration/mark-lviii-foundation"
ORIGINS = {
    "https://github.com/tarikk786786/AYAT-new-personal",
    "https://github.com/tarikk786786/AYAT-new-personal.git",
    "git@github.com:tarikk786786/AYAT-new-personal.git",
    "ssh://git@github.com/tarikk786786/AYAT-new-personal.git",
}

def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return result.stdout.strip()

def prepare(destination: Path | None) -> Path:
    root = Path(git(Path.cwd(), "rev-parse", "--show-toplevel")).resolve()
    if git(root, "remote", "get-url", "origin") not in ORIGINS:
        raise ValueError("Run only inside the canonical AYAT-new-personal checkout.")
    if git(root, "branch", "--show-current") != BRANCH:
        raise ValueError(f"Switch to {BRANCH} first; main must stay untouched.")
    if git(root, "status", "--porcelain"):
        raise ValueError("Working tree is dirty. Preserve/reconcile changes before preparing baseline.")
    dest = (destination or (root.parent / "AYAT-mark-baseline")).resolve()
    if dest == root or root in dest.parents or dest in root.parents:
        raise ValueError("Baseline must be outside the canonical working tree.")
    if dest.exists():
        raise ValueError(f"Destination already exists; refusing overwrite: {dest}")
    if not dest.parent.is_dir():
        raise ValueError("Destination parent directory does not exist.")
    git(root, "fetch", "--no-tags", "--no-recurse-submodules", UPSTREAM, REVISION)
    if git(root, "rev-parse", "FETCH_HEAD") != REVISION:
        raise RuntimeError("Fetched source revision did not match the pinned revision.")
    git(root, "worktree", "add", "--detach", str(dest), REVISION)
    if git(dest, "rev-parse", "HEAD") != REVISION:
        raise RuntimeError("Worktree revision mismatch. Inspect manually; no automatic cleanup.")
    required = ["LICENSE", "main.py", "ui.py", "requirements.txt", "AGENTS.md",
                "providers/engine_pipeline.py", "core/action_loader.py"]
    missing = [p for p in required if not (dest / p).is_file()]
    if missing:
        raise RuntimeError(f"Expected source files missing: {missing}. Inspect worktree manually.")
    if "CC BY-NC 4.0" not in (dest / "LICENSE").read_text(encoding="utf-8"):
        raise RuntimeError("Expected license marker missing; inspect manually before use.")
    return dest

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--accept-noncommercial", action="store_true",
                        help="Acknowledge CC BY-NC personal noncommercial baseline and review obligations.")
    parser.add_argument("--destination", type=Path,
                        help="New sibling directory; default AYAT-mark-baseline. Never overwrites.")
    args = parser.parse_args()
    if not args.accept_noncommercial:
        parser.error("Read docs/MARK_MIGRATION.md and acknowledge noncommercial use first.")
    try:
        dest = prepare(args.destination)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Baseline preparation blocked: {exc}", file=sys.stderr)
        if isinstance(exc, subprocess.CalledProcessError) and exc.stderr:
            print(exc.stderr.strip(), file=sys.stderr)
        return 1
    print(f"Pinned source prepared at: {dest}")
    print(f"Revision: {REVISION}")
    print("No dependencies installed; no upstream code executed. Baseline hardware acceptance is pending.")
    print("Follow docs/MARK_MIGRATION.md in the canonical checkout. Do not run two assistants.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
