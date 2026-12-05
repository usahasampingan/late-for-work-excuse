"""Entry program for make.fun bounty "One Line Only: The Late-for-Work
Excuse Contest".

Slug: u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
Contract: program/v1, Python 3.13, runs offline with no network,
at most 60 seconds. Writes exactly one text to /output/entry.txt:
UTF-8, 1-120 characters, exactly one sentence that is an excuse for
being late to work.

The excuse is baked in as a constant (the program runs offline, so it
cannot fetch anything at grade time). The program does real work:
it validates the excuse against the gate (length, single sentence,
non-whitespace, UTF-8) before writing, so a bad line fails loudly
here instead of silently failing the sealed gate on the server.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late, my GPS got into an argument with my car "
    "and they both refused to move until I apologized."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(excuse: str) -> None:
    """Check the excuse against the bounty gate before writing it."""
    if not excuse or not excuse.strip():
        raise ValueError("excuse is empty or only whitespace")
    encoded = excuse.encode("utf-8")
    if not 1 <= len(excuse) <= 120:
        raise ValueError(f"excuse is {len(excuse)} characters, must be 1-120")
    if excuse.count(".") != 1 or not excuse.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending with '.'")
    if len(encoded) != len(excuse):
        # Gate counts characters; keep the entry plain ASCII so the
        # byte count and character count agree.
        raise ValueError("excuse must be plain ASCII")


def main() -> int:
    validate(EXCUSE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write with an explicit mode so the file is world-readable
    # (the grader reads outputs as another user; mode 0600 fails).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
