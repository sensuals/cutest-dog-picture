#!/usr/bin/env python3
"""Cutest Dog Picture Showdown: write the chosen picture to /output/entry.png.

Stdlib only, no network, deterministic: the picture bytes are a literal
asset in this repository (puppy.jpg), copied byte for byte to the output
path on every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "puppy.jpg"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
