"""Write and verify a dying phone's one-line farewell.
The screenshot reversal gives the phone one concrete, compact final twist.
"""

import hashlib
import os
from pathlib import Path
import tempfile


LINE = "Screenshot this: I'm about to become one."


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        return directory
    directory = Path("out")
    try:
        directory.mkdir(parents=True, exist_ok=True)
    except OSError:
        directory = Path(tempfile.mkdtemp(prefix="makefun-last-words-"))
    return directory


def main() -> None:
    data = LINE.encode("utf-8")
    destination = output_directory() / "entry.txt"
    destination.write_bytes(data)
    actual = destination.read_bytes()
    text = actual.decode("utf-8")
    if actual != data:
        raise ValueError("Entry bytes differ from the chosen line's UTF-8 bytes")
    if text != LINE:
        raise ValueError("Entry content differs from the chosen line")
    if not 1 <= len(text) <= 200:
        raise ValueError("Entry length must be between 1 and 200 characters")
    if "\r" in text or "\n" in text:
        raise ValueError("Entry must be a single line without CR or LF")
    if actual.endswith((b"\r", b"\n")):
        raise ValueError("Entry must not end with a newline")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
