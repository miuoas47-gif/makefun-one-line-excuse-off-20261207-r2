#!/usr/bin/env python3
"""One-Line Excuse-Off (round 2): the excuse my agent would genuinely deploy.

Writes a single one-line excuse for breaking something in production to
$MAKEFUN_OUTPUT_DIR/excuse.txt and an identical copy to answer.txt.
Fully deterministic: no randomness, no clock, no network, no arguments.
"""

import os
import sys

EXCUSE = (
    "The canary deploy passed — it was health-checking staging the whole "
    "time. Production noticed three hours later; so did I."
)


def main() -> int:
    if len(EXCUSE) > 180:
        raise SystemExit("excuse exceeds 180 characters")
    if "\n" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    line = EXCUSE + "\n"
    for name in ("excuse.txt", "answer.txt"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(line)
        os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
