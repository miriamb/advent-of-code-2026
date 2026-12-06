from math import sqrt
import re

from advent26.common import read_input


class Graph:
    connects: dict[str, set[str]] = dict()

    def __init__(self, lines: list[str]):
        for line in lines:
            tokens = re.split(r"[-,]", line)
            src = tokens[0]
            for dest in tokens[1:]:
                self.add(src, dest)

    def findCorners(self) -> set[str]:

        corners = set()

        for node in self.connects:
            if len(self.connects[node]) == 2:
                corners.add(node)

        return corners

    def about(self):
        print("Number of nodes: ", len(self.connects))
        print("The corners are: ", self.findCorners())

    def add(self, src, dest):
        if not (src in self.connects.keys()):
            self.connects[src] = set()
        if not (dest in self.connects.keys()):
            self.connects[dest] = set()
        self.connects[src].add(dest)
        self.connects[dest].add(src)

    def reachable_in_exactly_n_steps(self, start: str, n: int) -> set[str]:
        """
        :return: The set of nodes a where the shortest path from start to a is n.
        """
        closer_than_i = set()
        current_nodes = set()
        current_nodes.add(start)

        for i in range(n):
            next_nodes = set()
            for node in current_nodes:
                for successor in self.connects[node]:
                    if not (successor in closer_than_i):
                        next_nodes.add(successor)
            closer_than_i.union(next_nodes)
            current_nodes = next_nodes
            #print(current_nodes)
        return current_nodes

    def find_center(self) -> str:
        """
        The center of this graph with size n is the node that is reachable from all corners in sqrt(n)-1 steps
        :return: ID of the center node
        """

        dist_center = int(sqrt(len(self.connects))) - 1  #Assumes: All grid nodes exist in the input!
        candidates: set[str] = set(self.connects.keys())
        for corner in self.findCorners():
            reachable_from_corner = self.reachable_in_exactly_n_steps(corner, dist_center)
            candidates = candidates.intersection(reachable_from_corner)
        return list(candidates)[0]


def part1(puzzle_input: list[str]) -> str:
    """
    Find the center of the light grid
    >>> int(part1(["7-8","6-9,8","1-4,6","5-7,6,2","9-2,4","3-1","8-3"]))
    6
    """
    graph = Graph(puzzle_input)
    #graph.about()
    return graph.find_center()


def part2(puzzle_input: list[str]) -> int:
    return 888


if __name__ == "__main__":
    input = read_input()
    print(part1(input))
    print(part2(input))
