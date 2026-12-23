"""Caught Red-Pawed - entry program.

Writes the finished picture to /output/entry.png. The picture was prepared
ahead of time and ships beside this file as picture.png, so this program
needs only the Python standard library: it copies the bytes and verifies
the PNG signature, dimensions, and size limit before finishing.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_DIMENSION = 1024


def output_dir() -> Path:
    """Return the grader output directory, honouring OUTPUT_DIR if set."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def verify_png(path: Path) -> tuple[int, int]:
    """Check the PNG signature and IHDR dimensions; return (width, height)."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("picture is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"picture is {width}x{height}, over 1024x1024")
    return width, height


def main() -> int:
    source = Path(__file__).resolve().parent / "picture.png"
    width, height = verify_png(source)

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents of the output directory, never the directory
    # itself: in the grader it is a mount point and removing it would fail.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    destination = out / "entry.png"
    shutil.copyfile(source, destination)
    verify_png(destination)
    print(f"wrote {destination} ({width}x{height}, {destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
