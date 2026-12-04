"""Bitcoin Price Call entry: write one 280-character forecast to entry.txt.

The forecast names a single BTC/USD price for 21:00 WIB (14:00 UTC) on
5 December 2026 with the reasoning behind that number. The text is embedded
in this file so every run writes identical bytes with no file lookup and no
dependence on the working directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "BTC $54,200 at 21:00 WIB 5 Dec 2026. After $1.8B in long liquidations "
    "flushed leverage to a $50,700 low, the NSA advisory itself said no "
    "immediate threat, so short-covering reclaims the $53,000 realized price "
    "but stalls under broken $55,000 support. Wrong if $50,700 breaks."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry text must be 1-280 characters"
    assert ENTRY_TEXT.strip(), "entry text must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
