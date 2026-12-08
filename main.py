#!/usr/bin/env python3
"""One-Line Memecoin Pitch — the entry program.

One sentence pitching an invented memecoin, with a completely straight
face: QuantumFud ($QFUD), the only memecoin guaranteed quantum-proof.
The joke is topical — the week's crypto story is the quantum-panic
sell-off (NSA post-quantum warning, BTC $60,000 to $40,875, then the
Anthropic/OpenAI reassurance) — and the name and the pitch belong
together: a coin that was already worthless has nothing left for a
quantum computer to decrypt. Picked from 10 drafted candidates against
the judge brief (name+pitch fit, joke lands on first read, quotable
name, reads like a real pitch with a claim, fresh angle) and revised
once. No coin is bought, sold or promoted; the whole contest is the
name and the line.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "QuantumFud ($QFUD): the only memecoin guaranteed quantum-proof — it "
    "was already worthless before the computers arrived, so there is "
    "nothing left to decrypt."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(text)} chars)", flush=True)
    return target


if __name__ == "__main__":
    write_entry()
