#!/usr/bin/env python3
"""Write okf-manifest.json for the OKF workbench viewer (index.html).

The viewer fetches every markdown file listed in the manifest at load, so it
always renders what is in the repo. GitHub Pages cannot list directories, so
re-run this after adding, renaming or deleting markdown files:

    python3 gen_manifest.py            # run from the bundle root
    python3 gen_manifest.py path/to/bundle

Editing the text of an existing file needs no re-run.
"""
import json
import os
import sys
from datetime import datetime, timezone

SKIP_DIRS = {".git", "viz", "node_modules", "okf", "_site"}


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        for name in sorted(filenames):
            if not name.endswith(".md"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, name), root).replace(os.sep, "/")
            if rel.count("/") == 0 and name not in {
                "index.md", "RECONCILIATION.md", "TRACEABILITY.md", "OKF_SCHEMA.md"
            }:
                continue  # README.md and other root notes are not bundle pages
            files.append({"path": rel})
    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": files,
    }
    with open(os.path.join(root, "okf-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"okf-manifest.json: {len(files)} files")


if __name__ == "__main__":
    main()
