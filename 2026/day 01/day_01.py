"""
Advent of Code 2026 - Day 01
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
    57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

from collections import Counter
from functools import reduce

def solve(data, part2=False):
    result = 0
    data = [int(x) for x in data.splitlines()]
    c = Counter(data)
    if part2:
        common = c.most_common()[-3:]
    else:
        common = c.most_common(3)
    result = reduce(lambda x, y: x*y, [x[0] for x in common])

    return result


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == 186276


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 164978112


def test_example2():
    result = solve(EXAMPLE_DATA, part2=True)
    print(f"example 2: {result}")
    assert result == 193050


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 115458408


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()