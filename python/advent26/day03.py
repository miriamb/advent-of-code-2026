from dataclasses import dataclass
from itertools import combinations

from advent26.common import read_input

"""
Approach:
* Learning goal: OO Python
* Is the following performant enough? Check number of trees in input first. -> 1374
* For all combinations of 3 trees, check whether there is a tree at the 4th square point.
* Ensure we are counting every square only once - we will encounter it 3 times!
-> 1374 trees - 6*1374*1373*1372 combinations of 3 trees. It's stupid, those are not all valid, 
let's start with pairs from one line.

"""
@dataclass(frozen=True)
class Tree:

    TREE = "#"

    x: int
    y: int

    @staticmethod
    def get_trees_from_line(line: str, row: int) -> list[Tree]:
        result = list()
        for i in range(len(line)):
            if line[i] == Tree.TREE:
                result.append(Tree(i, row))
        return result


@dataclass(frozen=True)
class Square:
    top_left: Tree
    top_right: Tree
    bottom_left: Tree
    bottom_right: Tree


def part1(forrest_map: list[str]) -> int:
    """Foggy Forest - find number of squares

    >>> part1(["#...#",".....","..#.#",".....","#.#.#"])
    2
    """

    no_trees: int = 0
    for line in forrest_map:
        no_trees += line.count(Tree.TREE)
    print (no_trees)

    map_width = len(forrest_map[0])
    map_height = len(forrest_map)
    squares: set[Square] = set()

    #for line in puzzle_input:
    for row in range(map_height):
        line = forrest_map[row]
        # for each pair in line
        for top_pair in combinations(Tree.get_trees_from_line(line, row), 2):
            top_left: Tree
            top_right: Tree
            top_left, top_right = top_pair
            candidate_square_bottom = top_left.y + top_right.x - top_left.x
            if candidate_square_bottom < map_height:
                if forrest_map[candidate_square_bottom][top_left.x] == Tree.TREE and forrest_map[candidate_square_bottom][top_right.x] == Tree.TREE:
                    squares.add(Square(top_left, top_right, Tree(top_left.x, candidate_square_bottom), Tree(top_right.x, candidate_square_bottom)))
    for s in squares:
        print(s)
    return len(squares)
    # 10790 -- too high

def part2(puzzle_input: list[str]) -> int:
    """
    """
    return 666

if __name__ == "__main__":

    lines = read_input()
    print(part1(lines))
    print(part2(lines))
