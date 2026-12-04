"""Copy the finished entry to the make.fun output directory.

Locate entry.png beside this file via __file__ and copy it to the directory
specified by MAKEFUN_OUTPUT_DIR (default: /output), creating it if needed.
The operation uses only the Python standard library, is deterministic, and
requires no network access.
"""
import os
import shutil
from pathlib import Path


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).resolve().with_name("entry.png"), destination / "entry.png")


if __name__ == "__main__":
    main()
