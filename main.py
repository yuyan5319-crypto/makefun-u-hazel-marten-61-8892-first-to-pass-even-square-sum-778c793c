"""Sum of squares of the even integers on one line.

The grader places the test line in /input/<id>.in (the only file there)
and expects the answer in /output/<id>.out. When no such file exists
(local runs), the line is read from stdin and the answer printed.
Integers may have up to 1,000 digits, so exact Python integers are used.
Parity is read from the last digit, so odd values (however huge) never
need converting; only even values go through int().
"""

import os
import sys


def even_square_sum(data: bytes) -> int:
    # Self-check against the brief's examples: "1 2 3 4" -> 20,
    # "3 5 7" -> 0, "-2 0 5 10" -> 104, empty input -> 0.
    total = 0
    for token in data.split():
        # Last byte is the final digit; even integers end in 0,2,4,6,8.
        if token[-1] in b"02468":
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = "/input"
    output_dir = "/output"
    names = []
    if os.path.isdir(input_dir):
        names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if names:
        name = names[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(even_square_sum(data)) + "\n"
        os.makedirs(output_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(answer)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(even_square_sum(data)) + "\n")


if __name__ == "__main__":
    main()
