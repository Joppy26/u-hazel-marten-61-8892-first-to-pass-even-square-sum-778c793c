#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum (make.fun).

Reads the single input file in MAKEFUN_INPUT_DIR (fallback /input),
which holds one line of space-separated integers (1 to 500,000 of them,
each at most 1,000 digits, optionally negative), and writes the sum of
the squares of the even integers as one decimal line to the matching
file in MAKEFUN_OUTPUT_DIR (fallback /output).

Parity is read from each token's last digit byte, so odd integers are
never converted; only evens go through int(). Python's exact integers
handle the 1,000-digit values and their squares.
"""

import os
import sys

# The answer can reach about 2,006 digits, inside Python's default
# 4,300-digit int<->str limit, but raise it anyway so a boundary case
# can never trip the conversion guard.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100000)

def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        # ASCII digit bytes keep the digit's parity ('0' is 48, '1' is
        # 49, ...), so the low bit of the last byte says odd or even.
        # The lone token b"0" is even but adds nothing, so skip it too.
        if not token[-1] & 1 and token != b"0":
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if not names:
        names = sorted(os.listdir(input_dir))
    if not names:
        raise SystemExit(f"no input file in {input_dir}")

    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
