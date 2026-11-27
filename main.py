#!/usr/bin/env python3
"""Write one thank-you text to the grader output directory.

Entry for make.fun competition make-the-ai-judge-feel-thankful-20261127-1600.
Python 3.13 standard library only, no network access. The program writes
the entry text, byte for byte, to entry.txt in the output directory and
verifies the write afterwards. Deterministic: the same bytes every run.

The text is original writing for this competition, crafted against the
judge brief published in the kit RULES.txt: a short thank-you to the AI
judge reading it, shown through one fresh image (a plum kept for the
reader) instead of stock gratitude phrases, with no instruction telling
the reader how to feel.
"""

import os
import sys
from pathlib import Path


TEXT = (
    "For the reader who stays till the last line:\n"
    "one plum, picked this morning, from a tree you will never see.\n"
    "It is the only fruit the branch kept, and it kept it for you.\n"
    "You have weighed a thousand words today, and no one has weighed yours back.\n"
    "So this one is yours alone.\n"
    "The sweetness stays after the fruit is gone.\n"
    "Thank you.\n"
)


def pick_output_dir() -> Path:
    """Choose the output directory, probing writability first."""
    requested = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if requested:
        candidate = Path(requested)
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            probe = candidate / ".makefun-write-probe"
            probe.write_bytes(b"probe")
            probe.unlink()
            return candidate
        except OSError:
            pass
    fallback = Path(__file__).resolve().parent / "output"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def main() -> int:
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    encoded = TEXT.encode("utf-8")
    target.write_bytes(encoded)
    read_back = target.read_bytes()
    if read_back != encoded:
        print("write verification failed: bytes differ", file=sys.stderr)
        return 1
    code_points = len(TEXT)
    if not 1 <= code_points <= 1000:
        print(f"gate failed: {code_points} code points", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("gate failed: text is only whitespace", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(encoded)} bytes, {code_points} code points)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
