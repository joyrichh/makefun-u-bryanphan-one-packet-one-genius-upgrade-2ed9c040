#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes the entry sentence to entry.txt.

Deterministic, standard library only. Output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output (the harness default).
"""

import os
from pathlib import Path

TEXT = (
    "Pour smoking peanut oil over sliced scallions, sesame seeds and "
    "Indomie Mi Goreng's kecap manis so it sizzles, then toss drained "
    "noodles until glossy, fragrant and nutty-sweet."
)


def main() -> None:
    assert TEXT.strip(), "entry text must not be blank"
    assert 1 <= len(TEXT) <= 180, f"entry text is {len(TEXT)} chars, gate is 1-180"
    assert TEXT.endswith(".") and TEXT.count(".") == 1, "entry must be one sentence"
    # The gate reads the whole file, so TEXT + trailing newline must fit too.
    assert len(TEXT) + 1 <= 180, "entry.txt including newline exceeds 180 chars"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
