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

    def isTree(self, forrest_map: list[str]) -> bool:
        if self.x < len(forrest_map[0]) and self.y < len(forrest_map):
            return forrest_map[self.y][self.x] == Tree.TREE
        else:
            return False


class Square:
    def __init__(self, top_left: Tree, top_right: Tree, bottom_left: Tree, bottom_right: Tree):
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right

    def __asSet(self) -> set[Tree]:
        corners: set[Tree] = set()
        corners.add(self.top_left)
        corners.add(self.top_right)
        corners.add(self.bottom_right)
        corners.add(self.bottom_left)
        return corners

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Square):
            return NotImplemented

        return self.__asSet().__eq__(value.__asSet())

    def __hash__(self) -> int:
        return hash(self.top_left.x+self.top_right.x+self.bottom_left.x+self.bottom_right.x)

    def __repr__(self) -> str:
        return f"{self.top_left},{self.top_right},{self.bottom_left},{self.bottom_right}"


def part1(forrest_map: list[str]) -> int:
    """Foggy Forest - find number of squares

    >>> part1(["#...#",".....","..#.#",".....","#.#.#"])
    2
    """
    map_height = len(forrest_map)
    no_squares = 0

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
                    no_squares += 1
    return no_squares

def part2(forrest_map: list[str]) -> int:
    """ New square definition: Squares don't need to be aligned.
        4 trees form a square when
            (first try:) there are(n,m) so that from each corner n steps, rotate right, m steps lead to the next corner... :/
            (better:) all it's two neighboring corners have the same distance
    >>> part2([".#...","....#",".....","#....","...#."])
    1

    >>> part2(["..#..",".....","#...#",".....","..#.."])
    1

    >>> part2(["#..#..#",".......",".......","#..#..#",".......",".......","#..#..#"])
    6

    >>> part2(["#.###",".##.#","##.##",".#.#.",".##.#"])
    5
    """
    map_height = len(forrest_map)
    map_width = len(forrest_map[0])

    all_trees: list[Tree] = []
    for row in range(map_height):
       for col in range(map_width):
           if forrest_map[row][col]==Tree.TREE:
               all_trees.append(Tree(col, row))

    squares: set[Square] = set()
    for top_pair in combinations(all_trees, 2):
        top_left: Tree
        top_right: Tree
        top_left, top_right = top_pair
        # Check if these are part of a square
        dist_x = top_right.x - top_left.x
        dist_y = top_right.y - top_left.y
        bottom_left_candidate = Tree(top_left.x - dist_y, top_left.y + dist_x)
        bottom_right_candidate = Tree(top_right.x - dist_y, top_right.y + dist_x)
        #if (forrest_map[bottom_left_candidate.y][bottom_left_candidate.x] == Tree.TREE and forrest_map[bottom_right_candidate.y][bottom_right_candidate.x] == Tree.TREE):
        if bottom_left_candidate.isTree(forrest_map):
            if bottom_right_candidate.isTree(forrest_map):
                s = Square(top_left, top_right, bottom_left_candidate, bottom_right_candidate)
                squares.add(s)

    for s in squares:
        print(s)

    return len(squares)
    #2045 -- too high
    #2662 -- to high, obviously

if __name__ == "__main__":

    lines = read_input()
    print(part1(lines))
    print(part2(lines))
