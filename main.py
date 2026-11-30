#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — writes one original funny line
to /output/entry.txt.

The line is a one-line hotel review in a cat's voice: the human is the
hotel, the bed was already the cat's, the food came in a can, and the
staff woke the guest up to admire it. No cliche knocked-glass, 3am
feeding or cardboard-box material — the joke is the staff's service.
"""
import os

LINE = "One star: the bed was already mine, the food came in a can, and the staff woke me up to admire me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the sealed scorer: 1-159 chars of UTF-8 text, not only
    # whitespace, and a single line — no embedded newline or control char.
    assert 1 <= len(text) <= 159, f"line must be 1-159 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert all(ord(ch) >= 32 for ch in text), "no control chars"
    assert "  " not in text, "no double spaces — every word sets up the laugh"
    assert text.endswith("."), "entry ends on its punch"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
