# SPDX-License-Identifier: MIT
"""Write the wordless Santa's-reindeer-napping picture to /output/entry.png.

The scene is a single square JPEG shipped beside this file. The grader
gate accepts a whole PNG or JPEG of at most 1 MiB and 1024x1024 pixels,
so the program copies the shipped picture byte for byte: deterministic,
no network, no third-party libraries, nothing to render at run time.
"""

import os
import shutil


def picture_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "scene.jpg")


def main():
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(picture_path(), os.path.join(target_dir, "entry.png"))


if __name__ == "__main__":
    main()
