"""
Advent of Code 2026 - Day 08
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
Seed: abcde
Password start: 60
Password length: 8
"""

def parse(data):
    d = {}
    for line in data.splitlines():
        k, v = line.split(':')
        k_last = k.split()[-1]
        d[k_last.lower().strip()] = v.strip()

    return d['seed'], int(d['start']), int(d['length'])

def length_after(seed, N):
    return len(seed) + (N*(N+1)//2)

import math
def N_for_c(seed, c):
    if c <= len(seed):
        return 0
    N_estimate = round(math.sqrt(2*(c - len(seed))))
    N = N_estimate
    while length_after(seed, N) <= (c-1):
        N += 1
    return N


def test_N_for_c():
    assert N_for_c('abcde', 4) == 0
    assert N_for_c('abcde', 5) == 0
    assert N_for_c('abcde', 6) == 1
    assert N_for_c('abcde', 7) == 2
    assert N_for_c('abcde', 8) == 2
    assert N_for_c('abcde', 9) == 3
    assert N_for_c('abcde', 10) == 3
    assert N_for_c('abcde', 11) == 3
    assert N_for_c('abcde', 12) == 4


def char_at_c(seed, c):
    """Return char at 1-based index c"""
    # end case just pick from the seed directly
    if c <= len(seed):
        return seed[c-1]
    
    # find which step contains c
    N = N_for_c(seed, c)

    # what is the length before this step
    lN_1 = length_after(seed, N-1)

    # compute the offset in this step
    offset_in_N = c - lN_1 

    # based on this offset we can see where
    # the c char is copied from
    # we need to take into the account that the
    # extension in each step is reversed
    # for example if the offset is 1, it comes 
    # from the last element in the Step N "input"
    # the input chars for Step N are at
    # start and end at 1 for step Step 1
    # start at 2 and end at 3 for step 2
    # start at 3 and end at 5 for step 3 
    # start at 4 and end at 7 for step 4
    # so in general it starts at N and ends at N+N-1
    new_c = N+N-1-offset_in_N+1

    return char_at_c(seed, new_c)

def test_char_at_c():
    assert char_at_c('abcde', 1) == 'a'
    assert char_at_c('abcde', 6) == 'a'
    assert char_at_c('abcde', 7) == 'c'
    assert char_at_c('abcde', 8) == 'b'


def solve(data, part2=False):
    seed, start, length = parse(data)

    if part2:
        start += 100000000000000

    result = ''
    for c in range(start, start+length):
        result += char_at_c(seed, c)
    return result


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == 'dceacbed'


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 'vhmwnmfnvhmfctvh'


def test_example2():
    result = solve(EXAMPLE_DATA, part2=True)
    print(f"example 2: {result}")
    assert result == 'edebcaac'


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 'mwnctmhmwnctvhfm'


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()