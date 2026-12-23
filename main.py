"""Write one text message from an empty desk mug at 3 PM."""

import os
from pathlib import Path

MESSAGE = (
    "hi, 3pm, empty mug here. you just said 'let's circle back' "
    "out loud to nobody. refill me with coffee before you book a meeting about it."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE, encoding="utf-8")
    written = output.read_text(encoding="utf-8")
    if written != MESSAGE or not 1 <= len(written) <= 160:
        raise RuntimeError("entry text failed its read back check")


if __name__ == "__main__":
    main()
