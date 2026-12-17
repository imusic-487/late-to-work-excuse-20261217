"""Write a one-line excuse for being late to work."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — traffic crawled so slowly my GPS stopped "
    "giving directions and started recommending podcasts."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    primary = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
