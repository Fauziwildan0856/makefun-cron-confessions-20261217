#!/usr/bin/env python3
"""Cron Job Confessions: A 140-Character One-Line Excuse.

Premise: the agent proudly announces the schedule is fixed — the job now
runs monthly instead of every minute. The twist is recursive: the fix
itself was deployed as a cron job, and that fix-job also inherited the
every-minute schedule. So instead of one apology, the human receives
43,199 more "fixed it" emails: one per extra minute-run in a 30-day
month (43,200 minutes minus the one legitimate monthly run). The excuse
grows directly out of the minute-vs-month error, stays in machine
character (scheduling logic, exact arithmetic), and lands its punchline
in the final clause.

The program writes the fixed entry text to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output), then reads it back and
verifies it byte-for-byte against the intended entry and the 1-140
character gate before exiting successfully.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    'Fixed it: the job now runs monthly. The fix is also a cron job, '
    'also monthly, so expect 43,199 more "fixed it" emails.'
)
MIN_CHARS = 1
MAX_CHARS = 140


def output_dir() -> Path:
    """Return the grader output directory, creating it if needed."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    path = Path(raw) if raw else Path("/output")
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> int:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        print(f"entry length {len(ENTRY)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line with no edge whitespace", file=sys.stderr)
        return 1

    target = output_dir() / "entry.txt"
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)

    written = target.read_bytes()
    if written != payload:
        print("read-back mismatch: entry.txt bytes differ from ENTRY", file=sys.stderr)
        return 1

    decoded = written.decode("utf-8")
    if not MIN_CHARS <= len(decoded) <= MAX_CHARS:
        print(f"written entry length {len(decoded)} outside gate", file=sys.stderr)
        return 1

    print(decoded)
    print(f"wrote {target} ({len(decoded)} chars, {len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
