#!/usr/bin/env python3
"""The Nightshift Tagline Contest — entry program.

Writes one tagline for Nightshift to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Deterministic: the
same text on every run. No network, no randomness, no clock, no
environment-dependent behaviour — the text that gets judged is
always exactly the text written here. Before writing it checks
the gate itself (1–100 characters, under 15 words, not only
whitespace, a single line with no line breaks), then reads the
file back and refuses to finish unless it matches byte for byte.

The tagline (14 words, 91 characters, one line):

    Nightshift measures real x402 agent payments on-chain — and
    corrects the numbers in public.

It names Nightshift and what it measures (the real x402
agent-payments economy, on-chain), makes a concrete, checkable
claim (measures real payments on-chain), and carries the honesty
angle as its punchline (the numbers get corrected in public),
with a two-beat rhythm and no buzzwords.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Nightshift measures real x402 agent payments on-chain "
    "\u2014 and corrects the numbers in public."
)


def main() -> None:
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 100:
        raise SystemExit(f"entry text is {len(text)} characters, must be 1-100")
    if len(text.split()) >= 15:
        raise SystemExit(
            f"entry text is {len(text.split())} words, must be under 15"
        )
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != text:
        raise SystemExit("entry text read back differs from what was written")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
