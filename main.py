"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best upgrade line for a pack of instant noodles as one
plain-text sentence (max 180 characters) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).

Standard library only. Fully deterministic: the same line every run.
"""

import os

# The entry: one specific, cheap, real-world upgrade.
# Peanut butter melts into the broth as a rich base, lime juice cuts through
# the salt and fat, and a soft egg on top makes it eat like a restaurant bowl.
ENTRY = (
    "Stir a spoonful of peanut butter and lime juice into the broth, "
    "top with a soft egg \u2014 the fat carries the spice, the acid "
    "lifts it, and a 20-cent pack eats like dan dan noodles."
)

MAX_CHARS = 180


def main() -> None:
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
