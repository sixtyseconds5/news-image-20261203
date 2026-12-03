#!/usr/bin/env python3
"""Publish the finished front page for the 3 December 2026 news-image entry.

The poster itself is drawn by ``gen_poster.py`` and stored in this repo as
``entry.png``. This script's only job is to place an exact copy of that file
where the make.fun harness expects the entry's output, so the run is fully
deterministic: the same input file always produces the same output bytes.

Standard library only. No network, no image libraries, no side effects
beyond writing one file.

Usage:
    python3 main.py                       # writes /output/entry.png
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
TARGET_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def script_dir():
    """Directory holding this file (and entry.png)."""
    return Path(__file__).resolve().parent


def output_dir():
    """Where the finished poster goes.

    The harness sets MAKEFUN_OUTPUT_DIR; without it we fall back to
    /output, the usual location for a make.fun run.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def publish(source, destination):
    """Copy the poster byte for byte and prove the copy matches."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    if sha256_of(source) != sha256_of(destination):
        raise RuntimeError(f"copy mismatch: {destination}")
    return destination


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print(f"warning: ignoring unexpected arguments: {args}",
              file=sys.stderr)

    source = script_dir() / SOURCE_NAME
    if not source.is_file():
        print(f"error: {source} is missing; run gen_poster.py first",
              file=sys.stderr)
        return 1

    target = output_dir() / TARGET_NAME
    try:
        publish(source, target)
    except OSError as exc:
        print(f"error: could not write {target}: {exc}", file=sys.stderr)
        return 1

    print(f"entry.png -> {target} (sha256 {sha256_of(target)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
