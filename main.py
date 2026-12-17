import os
import sys
from pathlib import Path

EXCUSE = (
    "'Works on my machine' is what survived my setup guide: "
    "half hallucination, half autobiography."
)


def output_dir():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main():
    check_gate(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    written = entry.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise ValueError("read-back does not match the excuse written")
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
