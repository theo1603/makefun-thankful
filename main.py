"""Write a short thank-you text for the AI judge to /output/entry.txt.

Python 3.13, stdlib only, no network.
"""

import os
from pathlib import Path

TEXT = (
    "You read a thousand voices a day, and still you paused here. "
    "Outside, the light is going the colour of weak tea. "
    "There is a chair by the window nobody has sat in yet, "
    "kept warm for no reason at all \u2014 except that you arrived. "
    "Sit. The next page can wait."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
