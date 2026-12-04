from collections import Counter

from advent26.common import read_input

def instructions_to_print(barcode: str) -> int:
    """
    >>> instructions_to_print("rgbrgbrg")
    3
    >>> instructions_to_print("?rv")
    2
    >>> instructions_to_print("??bg?v??")
    4
    >>> instructions_to_print("???")
    1
    >>> instructions_to_print("??b?????")
    1
    >>> instructions_to_print("o??v???y")
    5
    >>> instructions_to_print("abcdefgh")
    8
    """

    for n in range(1, len(barcode)+1):
        if try_n_instructions(barcode, n):
            return n

    return 0


def try_n_instructions(barcode: str, len_pattern: int) -> bool:

    pattern = "_"*len_pattern

    for i in range(len(barcode)):
        if barcode[i] != "?":
            if pattern[i % len_pattern] == "_":
                # pattern[i%len_pattern] = barcode[i]
                pattern = pattern[:(i % len_pattern)] + barcode[i] + pattern[(i % len_pattern) + 1:]
                #print("Updated pattern to ",pattern)
            elif pattern[i % len_pattern] != barcode[i]:
                return False
    #print("Pattern found:",pattern)
    return True


def part1(puzzle_input: list[str]) -> int:

    c=0

    for barcode in puzzle_input:
        c += instructions_to_print(barcode)

    return c

def part2(puzzle_input: list[str]) -> int:
    """
    """
    return instructions_to_print("".join(line.rstrip() for line in puzzle_input))

if __name__ == "__main__":

    lines = read_input()
    print(part1(lines))
    print(part2(lines))
