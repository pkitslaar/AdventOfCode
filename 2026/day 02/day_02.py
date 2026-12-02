"""
Advent of Code 2026 - Day 02
Pieter Kitslaar
"""

WAYPOINT_PATTERN = "roygbv"

LUT = {}
for s in WAYPOINT_PATTERN:
  for t in WAYPOINT_PATTERN:
    s_index = WAYPOINT_PATTERN.index(s)
    t_index = WAYPOINT_PATTERN.index(t)
    if s == t:
      LUT[(s, t)] = len(WAYPOINT_PATTERN)
    else:
      LUT[(s, t)] = t_index - s_index if t_index >= s_index else t_index - s_index + len(WAYPOINT_PATTERN)
    

EXAMPLE_DATA = """\
"""

import pytest

def solve(data, part2=False):
    result = 0
    if not part2:
        data = 'r'+data
        for i in range(len(data)-1):
            s, t = data[i], data[i+1]
            d = LUT[(s, t)]
            result += d
    else:
        max_route = ['r']
        data = list(data)
        while data:
            t_d = [(t, LUT[(max_route[-1], t)]) for t in data]
            t_d.sort(key=lambda x: x[1], reverse=True)
            max_t, max_d = t_d[0]
            data.remove(max_t)
            max_route.append(max_t)
            result += max_d
    return result

@pytest.mark.parametrize("route, expected", [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35)])
def test_example(route, expected):
    result = solve(route)
    print(f"example: {result}")
    assert result == expected


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 3268

@pytest.mark.parametrize("route, expected", [
    ("rybryb", 32), 
    ("vrvbvg", 33)
])
def test_example2(route, expected):
    result = solve(route, part2=True)
    print(f"example 2: {result}")
    assert result == expected


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 5575


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read().strip()