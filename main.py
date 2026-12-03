"""Where the GPS Finally Gives Up — the navigation device quits out loud.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 200-character limit.
"""

import os

ENTRY = "Recalculating\u2026 recalculating\u2026 you know what, I've recalculated 47 times and you're still in a cornfield. Good luck \u2014 I'm going home."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
