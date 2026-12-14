"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

The entry image ships in this repository as loaf.png (1024x1024).
This program validates it against the gate (PNG, <=1024x1024,
<=1 MiB) and writes it to /output/entry.png for the judge.

The picture: a flour-dusted robot hoists its first sourdough overhead
on a board while the lopsided loaf slides off the edge — pride and
impending slapstick in one frame, warm kitchen light, flour cloud.
"""

import os
import shutil
import struct

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(path: str) -> tuple[int, int]:
    """Read (width, height) from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == PNG_MAGIC, "not a PNG"
    assert head[12:16] == b"IHDR", "PNG missing IHDR"
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "loaf.png")
    assert os.path.isfile(src), "loaf.png missing from repository"
    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, size
    width, height = png_size(src)
    assert width <= MAX_DIM and height <= MAX_DIM, (width, height)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.png"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.png"
    shutil.copyfile(src, out)
    print(f"entry.png {width}x{height} bytes={size} -> {out}")


if __name__ == "__main__":
    main()
