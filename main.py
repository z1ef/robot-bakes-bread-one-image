#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to entry.png in the output directory (the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output).
The picture (1024x1024 JPEG, 276,681 bytes) ships in this repository as
entry_image.jpg; this program copies its bytes verbatim, so every run
produces a byte-identical artifact.
"""
import os
import sys


def load_image_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "entry_image.jpg"),
        os.path.join(os.getcwd(), "entry_image.jpg"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "rb") as f:
                return f.read()
    raise FileNotFoundError("entry_image.jpg not found beside main.py")


def main():
    data = load_image_bytes()
    # Whole-JPEG check: SOI at the head, EOI at the tail (the gate requires
    # a complete image, so refuse to emit a truncated one).
    if len(data) < 4 or data[0:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("entry_image.jpg is not a whole JPEG")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    return 0


if __name__ == "__main__":
    sys.exit(main())
