# advent26/common
"""Shared code for parsing and other basic helpers"""

import sys

def read_input() -> list[str]:
    return sys.stdin.read().splitlines()


if __name__ == "__main__":
    print("Input length:", len(read_input()))
