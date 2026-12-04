"""make.fun entry: Turn $25 Into More in 7 Days: One Line.

Writes the single plan line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no randomness, no network,
no input files.
"""

import os

ENTRY = (
    "Day 1: buy 5 cases of 24 bottled waters at Costco, $4.99 each "
    "($24.95). Days 2-3: sell cold at $1 each at a youth soccer "
    "tournament = $120. Unsold? Sell at $0.50 each, still $60."
)


def main() -> None:
    # Gate check from the kit RULES.txt: 1-240 UTF-8 characters, one line.
    assert 1 <= len(ENTRY) <= 240, "entry out of gate length"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Only chmod the entry file itself, never the output directory:
    # the grader sandbox mounts /output read-only for the program user.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
