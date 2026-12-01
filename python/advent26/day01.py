from collections import Counter

from advent26.common import read_input

def part1(puzzle_input: list[str]) -> int:
    """Find the most common three numbers from the input and multiply them.

    >>> part1(["1","2","3","4","2","3","4","3","4","4"])
    24
    """

    type_counts = Counter(puzzle_input)
    most_commons = type_counts.most_common(3)

    return int(most_commons[0][0])*int(most_commons[1][0])*int(most_commons[2][0])


def part2(puzzle_input: list[str]) -> int:
    """Find the three least common numbers from the input and multiply them.

    >>> part2(["1","2","3","4","2","3","4","3","4","4"])
    6
    """

    type_counts = Counter(puzzle_input)
    least_commons = type_counts.most_common()[-3:] #Take the last three from a sorted list of the counts

    return int(least_commons[0][0])*int(least_commons[1][0])*int(least_commons[2][0])


if __name__ == "__main__":

    input = read_input()
    print(part1(input))
    print(part2(input))
