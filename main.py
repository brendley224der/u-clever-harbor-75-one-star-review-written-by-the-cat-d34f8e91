"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

Pure Python standard library only. Deterministic: the same text on every run.
"""

import os
from pathlib import Path

# Draft v1 revised: the closing line "He just works here" states the joke
# instead of landing it. "He just visits" flips the ownership — the cat
# lives here, the owner is the guest — which is the punchline.
REVIEW = (
    "One star. He bought a chair for his back, a keyboard for his typing, "
    "and forgot the lap. I live here. He just visits."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
