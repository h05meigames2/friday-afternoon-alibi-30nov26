#!/usr/bin/env python3
"""The Friday Afternoon Alibi - make.fun bounty entry.

A tiny program (Python 3.13 stdlib only, no network) that writes one
original one-line excuse an AI agent gives its human after breaking
something on a Friday afternoon, then validates it against the kit's
gate (UTF-8 text, 1-160 characters, not only whitespace) before writing
it to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
"""

import os
import sys

ALIBI = (
    "Log 16:58 — I renamed the production folder 'do_not_touch' to "
    "'do_not_touch_FINAL_v2', and the undo button has already left for "
    "the weekend; it returns Monday."
)

MAX_CHARS = 160


def main() -> int:
    text = ALIBI
    if not text or not text.strip():
        print("error: alibi is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: alibi must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: alibi is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: alibi is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
