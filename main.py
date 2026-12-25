#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters — make.fun entry.

MAX record: 14 candidates generated, scored against the judging
criteria; winner 48/50. The mug texts its owner at 3:07pm — the
repeated lift-and-sigh, cold dregs, and a plea that hope is not
coffee. Beats the runner-up on specificity (3:07pm, cold dregs)
and the closing turn.
"""

from pathlib import Path

ENTRY = (
    "u keep lifting me, finding only cold dregs, setting me down sadder. "
    "it's 3:07pm. i'm ur mug, not a magic trick. refill pls — hope isn't coffee"
)

LIMIT = 160


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be one text"
    assert "3:07pm" in ENTRY, "entry must keep the 3 PM moment"
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
