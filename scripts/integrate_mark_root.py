"""Import reviewed, pinned Mark-LVIII files into the AYAT root, without executing them.

Default is a dry run. Apply only after actual baseline testing and license review.
No source is downloaded by this helper, no existing files are overwritten, no
commit/push/merge of main occurs. Old scaffold remains in Git for capability review.
"""
from __future__ import annotations

import argparse
import io
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile

REVISION = "87ae1c6c50acbbee19020fe646b0f04512a70635"
BRANCH = "migration/mark-lviii-foundation"
ORIGINS = {
    "https://github.com/tarikk786786/AYAT-new-personal",
    "https://github.com/tarikk786786/AYAT-new-personal.git",
    "git@github.com:tarikk786786/AYAT-new-personal.git",
    "ssh://git@github.com/tarikk786786/AYAT-new-personal.git",
}
# Preserve AYAT's governing documents; retain upstream originals verbatim.
REMAP = {
    "AGENTS.md": "docs/upstream/MARK_AGENTS.md",
    "readme.md": "docs/upstream/MARK_README.md",
}
REQUIRED = {"LICENSE", "main.py", "ui.py", "requirements.txt",
            "providers/engine_pipeline.py", "core/action_loader.py", "gui/window.py"}

def git(root: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True
    ).stdout

def root_check() -> Path:
    root = Path(git(Path.cwd(), "rev-parse", "--show-toplevel").decode().strip()).resolve()
    if git(root, "remote", "get-url", "origin").decode().strip() not in ORIGINS:
        raise ValueError("Not the canonical AYAT checkout.")
    if git(root, "branch", "--show-current").decode().strip() != BRANCH:
        raise ValueError(f"Switch to {BRANCH}; do not import on main.")
    if git(root, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Working tree is dirty. Reconcile user changes first.")
    if git(root, "rev-parse", f"{REVISION}^{{commit}}").decode().strip() != REVISION:
        raise ValueError("Pinned upstream revision unavailable or mismatched.")
    return root

def read_plan(root: Path) -> list[tuple[Path, bytes, int]]:
    # git archive preserves tracked binary assets. Never unpack arbitrary paths.
    archive = git(root, "archive", "--format=tar", REVISION)
    existing = {p.decode().casefold() for p in git(root, "ls-files", "-z").split(b"\0") if p}
    seen: set[str] = set()
    source: set[str] = set()
    plan: list[tuple[Path, bytes, int]] = []
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tar:
        for member in tar:
            if member.isdir():
                continue
            if not member.isfile():
                raise ValueError(f"Unsupported archive entry: {member.name}")
            original = member.name
            source.add(original)
            relative = REMAP.get(original, original)
            path = PurePosixPath(relative)
            if (path.is_absolute() or not path.parts
                    or any(p in {"", ".", "..", ".git"} or ":" in p or "\\" in p
                           for p in path.parts)):
                raise ValueError(f"Unsafe archive path: {relative}")
            key = relative.casefold()
            target = root.joinpath(*path.parts)
            if key in seen or key in existing or target.exists() or target.is_symlink():
                raise ValueError(f"Collision, no files imported: {relative}")
            if any(parent.is_symlink() or (parent.exists() and not parent.is_dir())
                   for parent in target.parents if parent != root and root in parent.parents):
                raise ValueError(f"Unsafe destination parent: {relative}")
            if not target.resolve().is_relative_to(root):
                raise ValueError(f"Path escapes checkout: {relative}")
            seen.add(key)
            file = tar.extractfile(member)
            if file is None:
                raise ValueError(f"Cannot read {original}")
            plan.append((target, file.read(), member.mode))
    if not REQUIRED.issubset(source):
        raise ValueError(f"Missing pinned source files: {REQUIRED - source}")
    license_bytes = next(data for path, data, _ in plan if path == root / "LICENSE")
    if b"CC BY-NC 4.0" not in license_bytes:
        raise ValueError("Unexpected upstream license; inspect manually.")
    return plan

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--accept-noncommercial", action="store_true")
    parser.add_argument("--baseline-verified", action="store_true",
                        help="Owner confirms actual baseline tests and license review are documented.")
    args = parser.parse_args()
    if args.apply and not (args.accept_noncommercial and args.baseline_verified):
        parser.error("Apply requires documented baseline review and explicit license acknowledgement.")
    created: list[Path] = []
    try:
        root = root_check()
        plan = read_plan(root)
        for path, _, _ in plan:
            print(f"ADD {path.relative_to(root)}")
        print(f"{len(plan)} tracked upstream files. No overwrites.")
        if not args.apply:
            print("Dry run only. No files written.")
            return 0
        for path, data, mode in plan:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                created.append(path)
                out.write(data)
            if sys.platform != "win32":
                path.chmod(mode & 0o777)
        print("Source import complete locally. Not tested or committed.")
        print("Review git status/diff, license and dependency metadata. Use main.py as sole candidate entry point.")
        print("Do not publish derivative code until licensing is resolved.")
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError, tarfile.TarError) as exc:
        for path in reversed(created):
            try:
                path.unlink()
            except OSError:
                print(f"Manual cleanup required: {path}", file=sys.stderr)
        print(f"Import blocked: {exc}", file=sys.stderr)
        if isinstance(exc, subprocess.CalledProcessError):
            print(exc.stderr.decode(errors="replace"), file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
