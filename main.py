"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = "Forgive who you were yesterday \u2014 they got you here, and starting again is the thank-you."


def main() -> None:
    line = LINE.strip()
    assert line, "entry line must not be empty"
    assert 1 <= len(line) <= 120, f"entry line must be 1-120 chars, got {len(line)}"
    assert line.count(".") <= 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
