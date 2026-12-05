from functools import partial

def replace_digit(n, a, b) -> int:
    """
    >>> replace_digit(101, 1, 2)
    202
    """
    return int(str(n).replace(str(a), str(b)))

def bksp(n) -> int:
    """
    >>> bksp(1234)
    123
    """
    result_as_str = str(n)[:-1]
    if result_as_str != "":
        return int(result_as_str)
    else:
        return 0


def my_oct(n) -> int:
    """
    >>> my_oct(9)
    11
    """
    return int(oct(n)[2:])


def append(n, a) -> int:
    """
    >>> append(23,4)
    234
    """
    return int(str(n)+str(a))


def part1() -> int:
    """Not a generic solution, just solving for my input
    """

    results: set[int] = set()
    results.add(0)

    all_results: set[int] = set()

    for i in range(3):
        next_results = set()
        for n in results:
            next_results.add(append(n,2))
            next_results.add(append(n,3))
            next_results.add(n//3)
            next_results.add(replace_digit(n, 1, 9))
            next_results.add(my_oct(n))
            next_results.add(n*5)
            next_results.add(replace_digit(n, 0, 9))
            next_results.add(bksp(n))
            next_results.add(n*9)
        all_results = all_results.union(next_results)
        results = next_results

        for n in next_results:
            print(n)
        print("----")

    sum = 0
    for n in all_results:
        sum += n
    return sum

MAX = 9999

def safeguard(f, n):
    result = f(n)
    if result > MAX:
        return n
    else:
        return result


def part2() -> int:

    """Not a generic solution, just solving for my input
    """

    results: set[int] = set()
    results.add(0)

    all_results: set[int] = set()

    while True:
        next_results = set()
        for n in results:
            next_results.add(safeguard(partial(append, a=2),n))
            next_results.add(safeguard(partial(append, a=3),n))
            next_results.add(safeguard(lambda x : x//3, n))
            next_results.add(replace_digit(n, 1, 9))
            next_results.add(safeguard(my_oct, n))
            next_results.add(safeguard(lambda x: x*5, n))
            next_results.add(replace_digit(n, 0, 9))
            next_results.add(bksp(n))
            next_results.add(safeguard(lambda x: x*9, n))

        prev_count = len(all_results)
        all_results = all_results.union(next_results)
        if len(all_results) == prev_count:
            break
        results = next_results

        for n in next_results:
            print(n)
        print("----")

    sum = 0
    for n in all_results:
        sum += n
    return sum



if __name__ == "__main__":

    print(part1())
    print(part2())
