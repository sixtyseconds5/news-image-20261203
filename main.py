"""Entry point for news-image-20261203.

Copies the pre-built 1024x1024 front-page poster (entry.png, drawn locally
with Pillow by gen_poster.py) to the harness output directory. Standard
library only: the grading sandbox installs nothing, so this program must not
import Pillow or any other third-party package.

The output directory is MAKEFUN_OUTPUT_DIR when set, else /output when that
directory exists (the grading sandbox provides it).
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if outdir:
        os.makedirs(outdir, exist_ok=True)
        shutil.copyfile(src, os.path.join(outdir, "entry.png"))
    elif os.path.isdir("/output"):
        shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
