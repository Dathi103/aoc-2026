from collections import Counter
from functools import reduce
from operator import mul


def part1(data: str) -> int:
    c = Counter([int(ID) for ID in data.split()])
    return reduce(mul, [ID for (ID, _) in c.most_common()[:3]], 1)


def part2(data: str) -> int:
    c = Counter([int(ID) for ID in data.split()])
    return reduce(mul, [ID for (ID, _) in c.most_common()[::-1][:3]], 1)
