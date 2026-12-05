#!/usr/bin/env python3
"""Deliver the Friday 4 December 2026 front page.

Copies the entry image that ships in this repository to the grader's
output directory as entry.png. Standard library only, no network.
"""

import os
import shutil
import sys
from pathlib import Path

# Expected digest of the shipped front-page image (given by the build).
EXPECTED_DIGEST = "b8c251660b6eed4d2a2d723def0775143fe12dcee1530262efe80ce32a98c387"


def _dir_accepts_writes(candidate):
    """Return True when we can create and remove a file in candidate."""
    try:
        probe = candidate / ".write-probe.tmp"
        probe.write_bytes(b"probe")
        probe.unlink()
        return True
    except OSError:
        return False


def _pick_out_dir(script_home):
    """Choose the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if wanted:
        target = Path(wanted)
        if _dir_accepts_writes(target):
            return target
    fallback = script_home / "output"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def main():
    script_home = Path(__file__).resolve().parent
    source = script_home / "entry.png"
    if not source.is_file():
        print("error: entry.png missing beside main.py", file=sys.stderr)
        return 1

    out_dir = _pick_out_dir(script_home)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)

    import hashlib

    hasher = hashlib.sha256()
    with open(destination, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    written_digest = hasher.hexdigest()
    if written_digest != EXPECTED_DIGEST:
        print(
            f"error: copied file digest {written_digest} "
            f"does not match expected {EXPECTED_DIGEST}",
            file=sys.stderr,
        )
        return 1

    written = destination.stat().st_size
    print(f"verified: wrote {destination} ({written} bytes, sha256 ok)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
