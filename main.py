"""Write the iced matcha latte recipe entry.

The grader runs this as ``python3 -P -s /bot/main.py`` and reads
``/output/entry.txt``. ``MAKEFUN_OUTPUT_DIR`` may name another output
directory (used for local tests); without it the default is ``/output``.
"""

import os

ENTRY = (
    "Iced Matcha Latte (1 glass)\n"
    "Sift 4 g ceremonial matcha into a bowl. Add 60 g water and whisk "
    "briskly in an M shape for 20 seconds until frothy, with no lumps.\n"
    "Fill a glass with 100 g ice, add 12 g honey or sugar syrup and "
    "150 g cold milk, and stir. Pour the matcha slowly over the back "
    "of a spoon so it layers on top; stir before drinking.\n"
    "Tip: use 75°C water, not boiling, to keep the matcha sweet, not bitter."
)


def main() -> None:
    # Gate: UTF-8 text, 1-500 characters, not only white space.
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Fall back to the grader's default if a custom dir is unusable.
        if output_dir == "/output":
            raise
        output_dir = "/output"
        os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Make the file itself readable; never chmod the output directory,
    # which the grader may own.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
