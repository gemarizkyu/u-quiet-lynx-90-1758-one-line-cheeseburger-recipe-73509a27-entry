"""Write one McDonald's-style cheeseburger recipe to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Toast a soft sesame bun golden; sear a thin 45g salted beef patty "
    "60s/side, melt American cheese on it, add pickles, diced onion, "
    "ketchup, mustard; wrap 1 min."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1 to 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    if written != LINE:
        raise RuntimeError("entry.txt did not round-trip")
    print(f"wrote entry.txt {len(LINE)} chars")


if __name__ == "__main__":
    main()
