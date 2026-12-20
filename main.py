import os
from pathlib import Path

ENTRY = (
    "1 star: its bedside glow is lovely until 6:30, when it shrieks like "
    "I owe it money and the snooze button negotiates in 9-minute loans."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
