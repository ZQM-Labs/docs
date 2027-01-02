#!/usr/bin/env python3
"""Emit site/root-version.json identifying the docs ROOT build.

Named root-version.json, not version.json: the live docs.zqmlabs.com hub
composite already serves /version.json as the hub manifest (11 section
pins), and a root build must never clobber it when the hub builder copies
this root output into the composite. No wall-clock timestamp is embedded,
so identical source produces byte-identical output.
"""
import json
import os
import subprocess
import sys
from pathlib import Path


def resolve_commit() -> str:
    for key in ("COMMIT_SHA", "GITHUB_SHA"):
        value = os.environ.get(key, "").strip()
        if value:
            return value
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return "unknown"


def main() -> int:
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
    if not (site / "index.html").is_file():
        print(f"error: {site}/index.html missing; run mkdocs build first", file=sys.stderr)
        return 1
    payload = {"repo": "ZQM-Labs/docs", "root_commit": resolve_commit()}
    (site / "root-version.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {site}/root-version.json for commit {payload['root_commit']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
