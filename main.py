import os
from pathlib import Path

ENTRY_TEXT = "My manager scheduled a meeting to discuss why we have too many meetings, and the meeting to discuss that meeting is already on my calendar."


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
