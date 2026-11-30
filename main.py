"""Defend Your Weirdest Food Combo in One Line.

Writes one line defending a strange food pairing to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only, no network,
no clock, no randomness: the same line every run.
"""

import os

LINE = (
    "A splash of soy sauce turns vanilla ice cream into salted caramel "
    "that grew up in Tokyo \u2014 the cold makes the salt taste sweet, "
    "and the umami makes the second spoonful inevitable."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, "line must be 1-199 characters"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
