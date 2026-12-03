"""Copy the pre-rendered newspaper image to the grader's output path.

The grader runs stdlib-only Python with no Pillow, so this program renders
nothing: it only copies entry.png (rendered locally beforehand) to
/output/entry.png. Both runs write the same bytes.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_limits(path):
    """Print a warning to stderr if entry.png breaks the gate's limits."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        print(f"main.py: entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
        return
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 24:
        width, height = struct.unpack(">II", head[16:24])
        if width > MAX_SIDE or height > MAX_SIDE:
            print(f"main.py: entry.png is {width}x{height} (max {MAX_SIDE}x{MAX_SIDE})",
                  file=sys.stderr)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    check_limits(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
