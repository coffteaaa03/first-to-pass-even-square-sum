"""First-to-Pass Even-Square Sum solver.

Reads the single input file the grader places in the input directory
(MAKEFUN_INPUT_DIR, default /input) and writes the matching .out file
to the output directory (MAKEFUN_OUTPUT_DIR, default /output).

The input is one line of space-separated integers (up to 500,000 of
them, each up to 1,000 digits, optionally negative). The answer is the
exact sum of the squares of the even integers only, printed in decimal
followed by a newline. Parity is decided from the last digit byte, so
odd integers never reach int(); even ones are squared with Python's
arbitrary-precision integers, which keeps 1,000-digit inputs exact.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0] if names else os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    # Parity comes from the last digit byte ('0' is 48, even), so odd
    # integers -- including 1,000-digit ones -- never reach int().
    # Even integers, negative ones included, are squared exactly.
    total = sum(int(t) ** 2 for t in data.split() if t[-1] & 1 == 0)
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(str(total).encode() + b"\n")


if __name__ == "__main__":
    main()
