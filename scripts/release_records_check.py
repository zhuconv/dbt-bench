#!/usr/bin/env python3
"""Check that the release records still agree with each other and with the repository.

Four files describe the same 97 tasks, and nothing until now compared them:

    release/assets-v2.json              the current assets manifest
    release/manifests/test-v2.json      the harness manifests, one per split
    release/manifests/train-v2.json
    release/task-lists-v2.json          the published task list

Each manifest also records the sha256 of a task's `release/changes/<key>/CHANGES.md`.
That is the reference which went stale: a pull request edited eleven of those files and
did not regenerate the manifests, so for five days eleven entries named a hash no file in
the repository had. `sha256sum`-style checks cannot see it, because the file they name is
correct in `files.sha256`; what is wrong is a record INSIDE one tracked file about another.

Usage:
    python3 scripts/release_records_check.py            # exit 1 and say what disagrees
    python3 scripts/release_records_check.py --repo DIR
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

ASSETS = "release/assets-v2.json"
MANIFESTS = ("release/manifests/test-v2.json", "release/manifests/train-v2.json")
TASK_LIST = "release/task-lists-v2.json"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    bad = []

    def say(where, msg):
        bad.append(f"{where}: {msg}")

    assets = json.loads((repo / ASSETS).read_text())
    archives = assets["archives"]
    tag = assets["release_tag"]

    # 1. no record may still carry a placeholder. Staging parameterises the
    # release date, and the substitution at upload time is required rather than
    # cosmetic: a tag or URL holding "<release date>" has a space and angle
    # brackets in it, so no client can fetch it. The existing manifest tests
    # check only that a URL starts with the download base and ends with the
    # filename, which a placeholder passes.
    def unfetchable(value):
        return any(c.isspace() for c in value) or "<" in value or ">" in value

    if unfetchable(tag):
        say(ASSETS, f"release_tag is still a placeholder: {tag!r}")

    # 2. every archive filename carries its own task_version
    for key, rec in sorted(archives.items()):
        if rec["task_version"] not in rec["filename"]:
            say(ASSETS, f"{key}: filename {rec['filename']!r} does not carry task_version {rec['task_version']!r}")

    # 3. the manifests: the changes reference, and every archive field against assets
    seen = {}
    for m in MANIFESTS:
        man = json.loads((repo / m).read_text())
        tasks = man["tasks"]
        if len(tasks) != man.get("task_count", len(tasks)):
            say(m, f"task_count {man.get('task_count')} but {len(tasks)} tasks")
        for t in tasks:
            key = t["task_key"]
            if key in seen:
                say(m, f"{key}: also in {seen[key]}")
            seen[key] = m
            rec = archives.get(key)
            if rec is None:
                say(m, f"{key}: not in {ASSETS}")
                continue
            ch = t.get("changes") or {}
            p = repo / ch.get("path", "")
            if not ch.get("path") or not p.is_file():
                say(m, f"{key}: changes.path {ch.get('path')!r} is not a file")
            else:
                actual = sha256_of(p)
                if actual != ch.get("sha256"):
                    say(m, f"{key}: changes.sha256 names {str(ch.get('sha256'))[:12]} but {ch['path']} is {actual[:12]}")
            if t.get("task_version") != rec["task_version"]:
                say(m, f"{key}: task_version {t.get('task_version')} vs {ASSETS}'s {rec['task_version']}")
            arc = t.get("archive") or {}
            for field in ("filename", "sha256", "tree_sha256", "tests_tree_sha256", "bytes"):
                if arc.get(field) != rec.get(field):
                    say(m, f"{key}: archive.{field} {arc.get(field)!r} vs {ASSETS}'s {rec.get(field)!r}")
            # The URL's shape belongs to the asset host, so check only what must
            # be true of it: it names THIS archive, in THIS release.
            url = arc.get("url") or ""
            if unfetchable(url):
                say(m, f"{key}: archive.url is still a placeholder: {url!r}")
            elif not url.endswith("/" + rec["filename"]):
                say(m, f"{key}: archive.url does not end with /{rec['filename']}: {url!r}")
            elif tag not in url:
                say(m, f"{key}: archive.url does not carry release_tag {tag!r}: {url!r}")

    missing = sorted(set(archives) - set(seen))
    if missing:
        say("release/manifests", f"{len(missing)} task(s) in {ASSETS} are in no manifest: {missing[:5]}")

    # 4. the task list
    tl = json.loads((repo / TASK_LIST).read_text())
    rows = tl["tasks"]
    if len(rows) != tl.get("task_count", len(rows)):
        say(TASK_LIST, f"task_count {tl.get('task_count')} but {len(rows)} rows")
    keys = set()
    for r in rows:
        key = r["key"]
        if key in keys:
            say(TASK_LIST, f"{key}: duplicated")
        keys.add(key)
        rec = archives.get(key)
        if rec is None:
            say(TASK_LIST, f"{key}: not in {ASSETS}")
            continue
        if r.get("archive_sha256") != rec["sha256"]:
            say(TASK_LIST, f"{key}: archive_sha256 {str(r.get('archive_sha256'))[:12]} vs {ASSETS}'s {rec['sha256'][:12]}")
        if r.get("tree_sha256") != rec["tree_sha256"]:
            say(TASK_LIST, f"{key}: tree_sha256 {str(r.get('tree_sha256'))[:12]} vs {ASSETS}'s {rec['tree_sha256'][:12]}")
    if keys != set(archives):
        say(TASK_LIST, f"its keys differ from {ASSETS}'s by {len(keys ^ set(archives))}")

    if bad:
        print(f"{len(bad)} disagreement(s) among the release records:", file=sys.stderr)
        for line in bad[:40]:
            print(f"    {line}", file=sys.stderr)
        if len(bad) > 40:
            print(f"    ... and {len(bad) - 40} more", file=sys.stderr)
        print(
            "\nThese records are generated. Regenerate the ones that are stale rather than\n"
            "editing them by hand: scripts/build_manifests.py writes the manifests.\n"
            "A placeholder means the release date has not been substituted yet; that\n"
            "substitution is required before the records are merged, not cosmetic.",
            file=sys.stderr,
        )
        return 1
    print(f"release records agree: {len(archives)} tasks across {ASSETS}, "
          f"{len(MANIFESTS)} manifests and {TASK_LIST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
