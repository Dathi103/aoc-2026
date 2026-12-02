from itertools import cycle
from collections import Counter


def part1(data: str):
    waypoints = cycle("oygbvr")
    instructions = list(data)
    steps = 0
    for i in instructions:
        steps += 1
        while i != next(waypoints):
            steps += 1
    return steps


def part2(data: str):
    counts = Counter(data)
    rearranged = ""
    for c in "rvbgyo":
        rearranged += c * counts.get(c, 0)
    return part1(rearranged)
