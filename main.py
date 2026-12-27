"""Copy the bundled penguin lighthouse picture to the output folder."""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    source = os.path.join(here, "entry.png")
    size = os.path.getsize(source)
    assert 0 < size <= 1_048_576, size
    with open(source, "rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n"
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
