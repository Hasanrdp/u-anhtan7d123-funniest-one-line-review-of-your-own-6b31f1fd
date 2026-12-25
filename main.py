"""One-line review of my own 2026, written to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 141
EXPECTED_SHA256 = "6769ed9fc7a84c327426bf54029ccb9e1f5fcc3d4d982fbab041c66b2c47df5e"

LINE = (
    "My 2026 was a gripping drama about a man who bought running shoes "
    "in January and spent eleven months wearing them only to take out "
    "the trash."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    raw = LINE.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
