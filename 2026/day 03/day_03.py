"""
Advent of Code 2026 - Day 03
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

def parse(data):
    grid = {}
    W, H = 0, 0
    for y, row in enumerate(data.splitlines()):
        for x, c in enumerate(row):
            if c == "#":
                grid[(y,x)] = True
            W = max(W, x+1)
        H = max(H, y+1)
    return grid, W, H

def solve(data, part2=False):
    grid, W, H = parse(data)
    result = 0
    for y_pos, x_pos in grid:
        if not part2:
            # see if there are other trees at fixed offsets
            # maximum offset is the smallest steps from the current position to reach
            # the edge of the map
            max_offset = min([W,H]) - max([y_pos, x_pos])
            for offset in range(1, max_offset):
                next_x = grid.get((y_pos, x_pos+offset), False)
                next_y = grid.get((y_pos + offset, x_pos), False)
                next_yx = grid.get((y_pos + offset, x_pos + offset))
                if next_x and next_y and next_yx:
                    result += 1
        else:
            max_a = W - x_pos
            max_b = H - y_pos
            y_n0, x_n0 = (y_pos, x_pos)
            for a in range(1, max_a):
                for b in range(0, max_b):
                    # first next canidate pos at x+a,y+b
                    y_n1, x_n1 = (y_n0 + b, x_n0 + a)
                    if not grid.get((y_n1, x_n1)):
                        continue
                    # now next post from previous is at x-b, y+a
                    y_n2, x_n2 = (y_n1 + a, x_n1 - b)
                    if not grid.get((y_n2, x_n2)):
                        continue
                    # final post from previous is at x - a, y - b
                    y_n3, x_n3 = (y_n2 - b, x_n2 - a)
                    if not grid.get((y_n3, x_n3)):
                        continue
                    result += 1
    return result


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == 2


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 384

EXAMPLE_DATA2 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

def test_example2():
    result = solve(EXAMPLE_DATA2, part2=True)
    print(f"example 2: {result}")
    assert result == 6


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 1785


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()