"""Entry script for The 2 AM Fridge Excuse competition."""

from pathlib import Path

ENTRY = "I'm not snacking at 2 AM — I'm the fridge's night auditor, and the cheesecake failed inspection.\n"

def main() -> None:
    """Write the entry text to /output/entry.txt."""
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
