import os
import sys
from pathlib import Path

TEXT = "I was waiting for a sign before replying. The sign said “wet floor.” I respected it for forty minutes."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main():
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
