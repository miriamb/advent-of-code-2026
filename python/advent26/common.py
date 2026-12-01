# advent26/common
"""Shared code for parsing and other basic helpers"""

import sys

def read_input_from_stdin() -> list[str]:
    return sys.stdin.read().splitlines()

def read_input_from_file(file_path: str) -> list[str]:
    f = open(file_path, encoding="utf-8")
    return f.read().splitlines()

def read_input() -> list[str]:
    if len(sys.argv) != 3 or sys.argv[1] != "-f":
        return read_input_from_stdin()
    else:
        return read_input_from_file(sys.argv[2])

if __name__ == "__main__":

    print("Input length:", len(read_input()))
