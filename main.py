#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the bundled AI-generated kitten picture to /output/entry.png.

The picture: a tiny ginger tabby kitten with huge amber eyes, batting
at a ball of red yarn on a cream knitted blanket in warm morning light.
It was generated once, reviewed against the judge's brief (warmth first,
a small scene beyond a plain portrait, no text), and shipped with this
repository as kitten.png so the program is fully self-contained and
deterministic: the same bytes go out on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

# Gate limits from competition.yaml: at most 1 MiB, at most 1024x1024 px.
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"bundled image too large: {size} bytes", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    # Sanity check: the output must be byte-identical to the bundled image,
    # so the picture the judge sees is exactly the one reviewed at build time.
    out_size = os.path.getsize(OUTPUT)
    if out_size != size:
        print("output size mismatch after copy", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as f_src, open(OUTPUT, "rb") as f_out:
        if f_src.read() != f_out.read():
            print("output bytes differ from bundled image", file=sys.stderr)
            return 1

    print(f"wrote {OUTPUT} ({out_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
