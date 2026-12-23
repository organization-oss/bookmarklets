#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

FILES = ['src/export-chat.js']

def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=".")
    root = Path(ap.parse_args().root)
    for name in FILES:
        if not (root / name).is_file():
            print(f"missing {name}", file=sys.stderr); return 1
    if 'bookmarklets' == "extensions":
        manifest = json.loads((root / "src" / "manifest.json").read_text())
        if manifest.get("manifest_version") != 3:
            print("manifest must be MV3", file=sys.stderr); return 1
    print('bookmarklets' + " validation ok")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
