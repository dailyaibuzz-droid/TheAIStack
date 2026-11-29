"""Validate a JSONL fine-tuning dataset before you burn GPU time on it.

One malformed line at row 2,000 is a rite of passage nobody needs.
Run:  uv run validate_data.py data/commit_style.jsonl
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REQUIRED_ROLES = ("user", "assistant")


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/commit_style.jsonl")
    problems = 0
    n = 0
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"line {n}: invalid JSON — {exc}")
            problems += 1
            continue
        msgs = row.get("messages")
        if not isinstance(msgs, list) or len(msgs) < 2:
            print(f"line {n}: needs a 'messages' list with user + assistant turns")
            problems += 1
            continue
        roles = [m.get("role") for m in msgs]
        if not all(r in ("system", "user", "assistant") for r in roles):
            print(f"line {n}: unknown role in {roles}")
            problems += 1
        for required in REQUIRED_ROLES:
            if required not in roles:
                print(f"line {n}: missing a '{required}' turn")
                problems += 1
        if any(not str(m.get("content", "")).strip() for m in msgs):
            print(f"line {n}: empty content in one of the turns")
            problems += 1

    if problems:
        sys.exit(f"{problems} problem(s) across {n} lines — fix before training.")
    print(f"OK: {n} lines, all valid. Remember to hold out ~10% for evaluation.")


if __name__ == "__main__":
    main()
