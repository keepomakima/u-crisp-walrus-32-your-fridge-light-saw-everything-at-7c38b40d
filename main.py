#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry v1.

Writes one line (147 characters) spoken by the fridge light at 3 a.m.
to /output/entry.txt. The line names the leftover concretely (the
wedding-cake top saved for the anniversary), gives the mumbled excuse
('Close enough to a year'), names who gets blamed (the husband), and
turns on its last clause: he brought two forks, so the intended
scapegoat is an accomplice. Stdlib only, deterministic, no network:
the grade run is a bare Python 3.13 image, so this runs under
python3 -P -s. A validate check fails fast before any write, and the
write is atomic with a read-back verification.
"""

import os
from pathlib import Path

LINE = (
    "At 3 a.m. I lit the wedding-cake top saved for your anniversary. "
    "'Close enough to a year,' you mumbled, blaming your husband. "
    "He brought two forks."
)
MAX_CHARS = 160


def validate_line(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"FAIL: line is {len(text)} characters, outside 1-{MAX_CHARS}")
    if not text.strip() or text != text.strip():
        raise SystemExit("FAIL: line must be non-whitespace without padding")
    if "\n" in text or "\r" in text:
        raise SystemExit("FAIL: line must be a single line")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(LINE, encoding="utf-8")
    os.replace(tmp_path, output_path)
    written = output_path.read_text(encoding="utf-8")
    if written != LINE:
        raise SystemExit("FAIL: entry.txt does not match the line exactly")
    validate_line(written)


if __name__ == "__main__":
    main()
