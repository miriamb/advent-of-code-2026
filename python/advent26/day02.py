from collections import Counter

from advent26.common import read_input

def distance(src: str, dest: str) -> int:
    """
    :return: Number of waypoints from a src waypoint to the next dest waypoint

    >>> distance("r", "r")
    6

    >>> distance("o", "g")
    2

    TODO if optimization required: Cache calculation
    """
    world = "roygbvroygbv"
    _, _, world_ahead = world.partition(src)
    return world_ahead.index(dest)+1


def part1(path: str) -> int:
    """
    A robot traveling through colorful waypoints.
    :param path: the robots path
    :return: number of waypoints traveled after following the path starting from a red waypoint before.

    >>> part1("obbvb")
    16

    >>> part1("roygbv")
    11

    """
    source = "r"
    traveled_distance = 0
    for next_waypoint in path:
        traveled_distance += distance(source, next_waypoint)
        source = next_waypoint

    return traveled_distance


def part2(path: str) -> int:
    """
    >>> part2("rybryb")
    32

    >>> part2("vrvbvg")
    33
    """

    max_distance = 0
    colors = "rvbgyo" # order matters!
    prev_color = "r"
    counter = Counter(path)

    for i in range(len(colors)):
        next_color = colors[i]
        if counter[next_color] > 0:
            # For the first waypoint of a type we will travel to, we really need to check how far it is from here
            max_distance += distance(prev_color, next_color)
            # Now we can jump ahead for the remaining waypoints of this type.
            max_distance += 6*(counter[next_color]-1)

            prev_color = next_color
    return max_distance

if __name__ == "__main__":

    line: list[str] = read_input()
    print(part1(line[0]))
    print(part2(line[0]))
