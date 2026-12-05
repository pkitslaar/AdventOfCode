"""
Advent of Code 2026 - Day 04
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

def solve_barcode(barcode):
    L = len(barcode)
    for n in range(1,L+1):
        r = solve_barcode_n(barcode, L, n)
        if r > -1:
            return r
    return -1

def test_solve_barcode():
    assert solve_barcode("ry?g") == 4

def solve_barcode_n(barcode, L, n):
        # chop into pieces of length n
        pieces = [barcode[i:i+n] for i in range(0, L, n)]
        if len(pieces) == 1:
            return n
        # add ? to short pieces
        pieces = [p + '?'*(n-len(p)) for p in pieces]
        assert all(len(p) == n for p in pieces)
        # for each index in the pieces check if they are
        # - all same char or
        # - all ?
        # - or same char mixed with ?
        solution = []
        for i in range(n):
            chars = set([p[i] for p in pieces])
            if len(chars) == 1 and '?' not in chars:
                solution.append(chars.pop())
                continue
            if all(c == '?' for c in chars):
                # all ? at this index
                solution.append('?')
                continue
            if len(chars) == 2 and '?' in chars:
                # single char with ?
                solution.append((chars - {'?'}).pop())
                continue
            # if we get here, chars has more than 2 different chars
            # can't solve this index
            return -1
        return len(solution)


def solve(data, part2=False):
    if part2:
        data = data.replace('\n','')
    result = 0
    for barcode in data.splitlines():
        r = solve_barcode(barcode)
        if r < 0:
            raise ValueError("can't solve barcode", barcode)
        result += r
    return result


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == 16


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 7920

EXAMPLE_DATA2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

def test_example2():
    result = solve(EXAMPLE_DATA2, part2=True)
    print(f"example 2: {result}")
    assert result == 16


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 1912


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()