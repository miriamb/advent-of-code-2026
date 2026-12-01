# advent26/common
"""Shared code for parsing and other basic helpers"""

import sys

def read_input() -> list[str]:
    input = []
    for line in sys.stdin:
        input.append(line.rstrip("\n"))
    return input


if __name__ == "__main__":
    print("Input length:", len(read_input()))



