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


def part1(puzzle_input: str) -> int:
    """
    A robot traveling through colorful waypoints.
    :param puzzle_input: the robots path
    :return: number of waypoints traveled after following the path starting from a red waypoint before.

    >>> part1("obbvb")
    16

    >>> part1("roygbv")
    11

    """
    path = puzzle_input
    source = "r"
    traveled_distance = 0
    for next_waypoint in path:
        traveled_distance += distance(source, next_waypoint)
        source = next_waypoint

    return traveled_distance


def analyze_path(path: str, waypoint: str) -> int:
    """
    >>> analyze_path("vrvbvg", "v")
    3
    >>> analyze_path("vrvbvg", "r")
    1
    """
    count = 0
    for position in path:
        if position == waypoint:
            count += 1
    return count


def part2(path: str) -> int:
    """
    >>> part2("rybryb")
    32

    >>> part2("vrvbvg")
    33
    """

    max_distance = 0
    colors = "rvbgyor" # order matters!
    prev_color = "r"
    for i in range(len(colors)-1):
        count = analyze_path(path, colors[i])
        if count > 0:
            # For the first waypoint of a type we will travel to, we really need to check how far it is from here
            max_distance += distance(prev_color, colors[i])
            prev_color = colors[i]
            # Now we can jump ahead for the remaining waypoints of this type.
            max_distance += 6*(count-1)
    return max_distance

if __name__ == "__main__":

    input = read_input()
    print(part1(input[0]))
    print(part2(input[0]))
