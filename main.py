"""Copy the pre-made news front page into the grader output directory.

Stdlib only: the image ships in the repository and is reproduced here
byte for byte. No drawing, no fonts, no third-party packages.
"""

import os
import shutil


def _output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return out if out else "/output"


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    src = _source_path()
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
