"""Entry point for Last Cookie Excuse: A One-Line Comedy Bout (V2)."""

EXCUSE = (
    "I ate the last cookie, brushed the crumbs onto my sleeping cat, "
    "and framed him."
)


def validate_excuse(line: str) -> str:
    """Ensure the excuse meets length, single-line, and format rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("Excuse must be a single line.")
    if len(line) > 160:
        raise ValueError(f"Excuse exceeds 160 chars ({len(line)}).")
    words = line.split()
    if not 12 <= len(words) <= 16:
        raise ValueError(f"Excuse must be 12-16 words (got {len(words)}).")
    if "http://" in line or "https://" in line:
        raise ValueError("Excuse must not contain a URL.")
    return line


def main() -> None:
    """Validate and print the single-line excuse."""
    print(validate_excuse(EXCUSE))


if __name__ == "__main__":
    main()
