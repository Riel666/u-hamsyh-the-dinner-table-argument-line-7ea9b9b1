"""One sharp, funny sentence arguing an unpopular food opinion — the line most likely to start an argument at a dinner table.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "Well-done steak isn’t a preference, it’s a confession that you never learned to trust the cow."


def main():
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
