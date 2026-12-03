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

class Tree:

    TREE = "#"

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    @staticmethod
    def get_trees_from_line(line: str, row: int) -> list[Tree]:
        result = list()
        for i in range(len(line)):
            if line[i] == Tree.TREE:
                result.append(Tree(i, row))
        return result



class Square:
    def __init__(self, top_left: Tree, top_right: Tree, bottom_left: Tree, bottom_right: Tree):
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right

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
            # check all candidates below the left tree
            for bottom_row in range(top_left.y, map_height):
                if forrest_map[bottom_row][top_left.x] == Tree.TREE and forrest_map[bottom_row][top_right.x] == Tree.TREE:
                    squares.add(Square(top_left, top_right, Tree(top_left.x, bottom_row), Tree(top_right.x, bottom_row)))
    print(squares)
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
