"""One-Liner Laughs entry: writes a single funny line to entry.txt.

The joke is written to the output directory given by MAKEFUN_OUTPUT_DIR
(default /output). Nothing is ever written into the repository directory.
The output is byte-identical across runs.
"""

import os

ENTRY = "I told my smart fridge I'm on a diet, so now it hides the cheese and tells the scale we're just friends."

# The line is a single sentence: setup (diet confession to the fridge),
# then the turn (the fridge takes sides and lies to the scale for me).


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
