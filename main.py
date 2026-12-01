#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry
(u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b).

Writes a single one-star review line to entry.txt in the output directory.
Output directory resolution order (grader sets MAKEFUN_OUTPUT_DIR):
  1. MAKEFUN_OUTPUT_DIR
  2. OUTPUT_DIR
  3. /output

Stdlib only. No network, no arguments.
"""

import os

LINE = (
    "One star. Lovely sunsets, but the landlord raised the rent, "
    "the tap water is full of microplastics, and the only way "
    "to check out is to die."
)


def resolve_output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    line = " ".join(LINE.split())
    if not line or len(line) > 159 or "\n" in line:
        raise SystemExit(
            f"entry line must be a single line of 1-159 characters "
            f"(got {len(line)})"
        )
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
