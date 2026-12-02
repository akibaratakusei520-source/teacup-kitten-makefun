"""Teacup Kitten — entry for make.fun's Cutest Kitten Picture Showdown.

Copies the bundled kitten picture (entry.png, 1024x1024) to /output/entry.png.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1_048_576, f"entry.png too large: {size} bytes"
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
