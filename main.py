#!/usr/bin/env python3
"""v7 entry point: copy the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.

Copy-only. Never deletes the output directory or its contents (bind-mount
safe: the grader's /output is a mount point; removing it fails EBUSY).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        print("MAKEFUN_OUTPUT_DIR not set", file=sys.stderr)
        return 2
    os.makedirs(out, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    print("copied %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
