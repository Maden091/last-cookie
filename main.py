from pathlib import Path
import os

LINE = "I ate the last cookie, brushed the crumbs onto my sleeping cat, and framed him."


def validate_single_line(text: str) -> str:
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Entry must be a single line without line breaks.")
    return text


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    line = validate_single_line(LINE)
    expected = f"{line}\n"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(expected, encoding="utf-8")
    if entry_path.read_text(encoding="utf-8") != expected:
        raise RuntimeError(f"Written entry does not match expected content: {entry_path}")
    print(line)


if __name__ == "__main__":
    main()
