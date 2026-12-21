"""Write the instant-noodle upgrade line (126 of 180 chars) for the judge."""

import os
from pathlib import Path

UPGRADE = (
    "Crack in a jammy egg, a knob of butter and chili crisp, and the "
    "broth turns silky, fiery and spoon-coating like a ramen bar's."
)


def emit() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(UPGRADE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
