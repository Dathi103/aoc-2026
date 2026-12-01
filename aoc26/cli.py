import argparse
import importlib
import sys
import time
from pathlib import Path

DAYS_DIR = Path(__file__).parent / "days"

TEMPLATE = """\
def part1(data: str):
    raise NotImplementedError


def part2(data: str):
    raise NotImplementedError
"""


def parse_day(s: str) -> int:
    return int(s.lower().removeprefix("day"))


def parse_part(s: str) -> str:
    # accepts part1, p1, 1
    return f"part{s[-1]}"


def scaffold(day: int) -> None:
    d = DAYS_DIR / f"day{day:02d}"
    if d.exists():
        sys.exit(f"{d} already exists")
    d.mkdir(parents=True)
    (d / "input.txt").touch()
    (d / "example.txt").touch()
    (d / "__init__.py").touch()
    (d / "solution.py").write_text(TEMPLATE)
    print(f"Created {d}")


def run(day: int, part: str, example: bool) -> None:
    name = f"day{day:02d}"
    try:
        mod = importlib.import_module(f"aoc26.days.{name}.solution")
    except ModuleNotFoundError:
        sys.exit(f"No solution for day {day}. Try: aoc26 new {day}")

    fn = getattr(mod, part, None)
    if fn is None:
        sys.exit(f"{name}/solution.py has no function '{part}'")

    path = DAYS_DIR / name / ("example.txt" if example else "input.txt")
    if not path.exists():
        sys.exit(f"Missing {path}")
    data = path.read_text().rstrip("\n")

    start = time.perf_counter()
    result = fn(data)
    elapsed = time.perf_counter() - start

    print(result)
    print(f"({elapsed * 1000:.2f} ms)", file=sys.stderr)


def main(argv=None) -> None:
    argv = sys.argv[1:] if argv is None else argv

    if argv and argv[0] == "new":
        if len(argv) != 2:
            sys.exit("usage: aoc26 new DAY")
        scaffold(parse_day(argv[1]))
        return

    p = argparse.ArgumentParser(
        prog="aoc26", description="Run Advent of Code 2026 solutions"
    )
    p.add_argument("day", help="day number, e.g. 1, 01, day01")
    p.add_argument("part", help="part1 or part2 (also: p1, 1)")
    p.add_argument(
        "-e",
        "--example",
        action="store_true",
        help="use example.txt instead of input.txt",
    )
    args = p.parse_args(argv)

    run(parse_day(args.day), parse_part(args.part), args.example)
