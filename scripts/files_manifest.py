#!/usr/bin/env python3
"""Check or write release/files.sha256.

The manifest lists the sha256 of every file tracked in this repository except
itself, which a checksum file cannot list. Two things have to hold, and
`sha256sum --check` only tests the second:

  1. the listed paths are exactly the tracked files minus the manifest, so a
     newly tracked file cannot go unlisted;
  2. every listed hash matches the file it names.

Usage:
    python3 scripts/files_manifest.py --check     # exit 1 and say what is wrong
    python3 scripts/files_manifest.py --write     # regenerate it
"""

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

MANIFEST = "release/files.sha256"

HEADER = """\
# sha256 of every file tracked in this repository, except this file.
# It describes the commit that last changed it:
#   git log -1 --format=%H -- release/files.sha256
# Verify from the repository root:
#   sha256sum --check release/files.sha256
# The release assets are not in this repository. Their checksums ship with
# each release as the SHA256SUMS asset.
"""


def tracked_files(repo: Path) -> list:
    out = subprocess.run(
        ["git", "-C", str(repo), "--no-optional-locks", "ls-files", "-z"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in out.split("\0") if p]


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_manifest(path: Path) -> dict:
    listed = {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            raise SystemExit(f"{MANIFEST}:{n}: not a '<sha256>  <path>' line: {line!r}")
        listed[parts[1]] = parts[0]
    return listed


def body(repo: Path, files: list) -> str:
    return "".join(f"{sha256_of(repo / p)}  {p}\n" for p in files if p != MANIFEST)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".", help="repository root (default: .)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    manifest = repo / MANIFEST
    files = tracked_files(repo)
    if MANIFEST not in files:
        raise SystemExit(f"{MANIFEST} is not tracked in {repo}")

    if a.write:
        manifest.write_text(HEADER + body(repo, files), encoding="utf-8")
        n = len(files) - 1
        print(f"wrote {MANIFEST}: {n} entries")
        return 0

    if not manifest.is_file():
        raise SystemExit(f"{MANIFEST} is missing")
    listed = read_manifest(manifest)
    expected = {p for p in files if p != MANIFEST}

    unlisted = sorted(expected - set(listed))
    stray = sorted(set(listed) - expected)
    absent, mismatch = [], []
    for p in sorted(expected & set(listed)):
        f = repo / p
        if not f.is_file():
            absent.append(p)
        elif sha256_of(f) != listed[p]:
            mismatch.append(p)

    def report(label, items):
        if not items:
            return
        print(f"{MANIFEST}: {len(items)} {label}", file=sys.stderr)
        for p in items[:20]:
            print(f"    {p}", file=sys.stderr)
        if len(items) > 20:
            print(f"    ... and {len(items) - 20} more", file=sys.stderr)

    report("tracked but not listed", unlisted)
    report("listed but not tracked", stray)
    report("listed but missing from the working tree", absent)
    report("listed with a hash that does not match", mismatch)

    if unlisted or stray or absent or mismatch:
        print(
            f"\n{MANIFEST} is out of date. Regenerate it with:\n"
            f"    python3 scripts/files_manifest.py --write",
            file=sys.stderr,
        )
        return 1
    print(f"{MANIFEST}: {len(listed)} entries, all present and matching")
    return 0


if __name__ == "__main__":
    sys.exit(main())
