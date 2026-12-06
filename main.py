#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the output directory.

Stdlib only. No network, no randomness, no modification: the output is
byte-identical to the source entry.png on every run.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = Path(out_dir) if out_dir else here / "output"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        print(f"error: size mismatch after copy: {target}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
