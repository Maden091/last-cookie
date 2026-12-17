"""Last Cookie Excuse: A One-Line Comedy Bout entry."""

import os
from pathlib import Path

EXCUSE = (
    "The last cookie had a chipped edge, so I quietly removed it "
    "from circulation for quality control."
)


def format_excuse(text: str) -> str:
    """Normalize and validate a single-line excuse within gate limits."""
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Excuse must be a non-empty single line")
    if len(cleaned) > 160:
        raise ValueError("Excuse exceeds 160 characters")
    if "http://" in cleaned or "https://" in cleaned:
        raise ValueError("Excuse must not contain URLs")
    return cleaned


def main() -> int:
    line = format_excuse(EXCUSE)
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    try:
        if output_path.parent.is_dir():
            output_path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
