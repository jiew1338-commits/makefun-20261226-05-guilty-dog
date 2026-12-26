#!/usr/bin/env python3
"""Guilty dog picture entry: publish entry.png to the output directory."""
import os
import shutil
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    assert source.is_file() and source.stat().st_size > 0
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    destination = out / "entry.png"
    shutil.copy(source, destination)
    print(destination.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
