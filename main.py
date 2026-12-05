import os
from pathlib import Path


ENTRY = (
    "Your first morning in Indonesia: Mount Bromo smoking above the clouds, "
    "your coffee still too hot to drink. Book the flight tonight."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
