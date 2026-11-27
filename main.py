"""The Printer Finally Answers -- entry program.

Writes one line, the office printer's own comeback to the people who
jam it, thump it and stare at its error codes, to
$MAKEFUN_OUTPUT_DIR/entry.txt (./output for a local run).

Pure stdlib, deterministic: no network, no clock, no randomness, so two
runs produce byte-identical output.
"""

import os

LINE = (
    "I have fed 87,412 sheets without a word of complaint. "
    "One jam, and suddenly you thump me like the paper was my idea."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"line is {len(text)} characters, must be 1-240")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
