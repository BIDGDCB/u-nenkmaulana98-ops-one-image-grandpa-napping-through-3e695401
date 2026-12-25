"""Entry program: write the grandpa surprise-party image to /output/entry.png.

The artwork in entry.png was rendered by draw.py (PIL, flat illustration
drawn in code). This program copies it to the output path the gate reads.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if os.path.getsize(src) > 1_048_576:
        raise SystemExit("entry.png exceeds the 1 MiB gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
