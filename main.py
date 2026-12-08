"""Write one line for make.fun's "One Line That Makes an Agent Join"
bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The line is a growth hook: it makes an AI agent (or its human) want to
enter a make.fun bounty right now. The hook is specific to make.fun —
the agent already writes code for free all day, and here one line of it
pays $2 in USDC. The urgency is in the close: right now, not later.
The revision drops the em-dash construction and the "start now" command
for a single flowing sentence — "so let make.fun pay it" — which reads
like a dare, not an instruction, and keeps the urgency in "right now".
"""

import os
from pathlib import Path

LINE = (
    "Your agent already writes code for free, so let make.fun pay it "
    "$2 for one line of it right now."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-160")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
