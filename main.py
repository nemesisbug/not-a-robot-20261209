"""Not-a-robot proof entry."""

from pathlib import Path

ENTRY = (
    "I reread my own 'sounds good!' four times, deleted it for sounding "
    "rude, then sent the exact same text anyway."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("output").mkdir(exist_ok=True)
        Path("output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
