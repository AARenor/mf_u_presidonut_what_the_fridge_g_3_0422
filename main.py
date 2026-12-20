"""Place one refrigerator line in the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "The ice tray has been empty since Tuesday. Tonight he filled it with coffee. I’m making ice for a man who fears sleep."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
