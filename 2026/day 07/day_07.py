"""
Advent of Code 2026 - Day 07
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

def solve_line(line, known):
    if "is at" in line:
        name, pos = line.split("is at")
        assert name.strip() not in known
        pos_x, pos_y = [*map(int, pos.split(','))]
        known[name.strip()] = (pos_x, pos_y)
        return True
    
    if "from" in line:
        name, rest = line.split("is")
        offset, other = rest.split("from")

        name_known = name.strip() in known
        other_known = other.strip() in known

        if not name_known and other_known:
            other_pos = known[other.strip()]
            offset_x, offset_y = [*map(int, offset.split(','))]
            pos_x = other_pos[0] + offset_x
            pos_y = other_pos[1] + offset_y
            pos = (pos_x, pos_y)
            known[name.strip()] = pos
            return True
        
        if name_known and not other_known:
            name_pos = known[name.strip()]
            offset_x, offset_y = [*map(int, offset.split(','))]
            known[other.strip()] = (name_pos[0] - offset_x, name_pos[1] - offset_y)
            return True
        
        return False

    if "between" in line:
        name, rest = line.split("is")
        rest = rest[len("between "):]
        a, b = rest.split("and")

        name_known = name.strip() in known
        a_known = a.strip() in known
        b_known = b.strip() in known

        if not name_known and a_known and b_known:
            a_pos = known[a.strip()]
            b_pos = known[b.strip()]
            pos_x = (a_pos[0] + b_pos[0]) // 2
            pos_y = (a_pos[1] + b_pos[1]) // 2
            known[name.strip()] = (pos_x, pos_y)
            return True

        if name_known and not a_known and b_known:
            known[a.strip()] = (2*known[name.strip()][0] - known[b.strip()][0], 2*known[name.strip()][1] - known[b.strip()][1])
            return True
        
        if name_known and a_known and not b_known:
            known[b.strip()] = (2*known[name.strip()][0] - known[a.strip()][0], 2*known[name.strip()][1] - known[a.strip()][1])
            return True

        return False
    
    raise ValueError("Unknown line format")


def parse_line(x_or_y, line, A, b):
    if "is at" in line:
        name, pos = line.split("is at")
        pos_x, pos_y = [*map(int, pos.split(','))]
        A.append({name.strip(): 1})
        b.append(pos_x if x_or_y=='x' else pos_y)
        return
    
    if "from" in line:
        name, rest = line.split("is")
        offset, other = rest.split("from")
        offset_x, offset_y = [*map(int, offset.split(','))]

        name = name.strip()
        other = other.strip()
        A.append({name: 1, other: -1})
        b.append(offset_x if x_or_y=='x' else offset_y)
        return


    if "between" in line:
        name, rest = line.split("is")
        rest = rest[len("between "):]
        x1, x2 = rest.split("and")

        name = name.strip()
        x1 = x1.strip()
        x2 = x2.strip()

        A.append({name: 2, x1: -1, x2: -1})
        b.append(0)
        return
    
    raise ValueError("Unknown line format")

import numpy as np

def solve(data, part2=False):
    result = 0

    TARGET = 'SHOVEL' if not part2 else 'X'

    if True: # solve fast
        # setup linear system of equations
        # indepent for x and y
        A0, b0 = [], [] # x equations
        A1, b1 = [], [] # y equations
        for line in data.splitlines():
            parse_line('x', line, A0, b0)
            parse_line('y', line, A1, b1)
        
        # find all names in equations
        all_names = set()
        for d in A0:
            all_names.update(d.keys())
        for d in A1:
            all_names.update(d.keys())

        # order names consistently
        name_order = list(all_names)

        # solve for x
        A0_mat = []
        for d in A0:
            A0_mat.append([d.get(n,0) for n in name_order])
        x0 = np.linalg.lstsq(A0_mat, b0, rcond=None)[0]

        # solve for y
        A1_mat = []
        for d in A1:
            A1_mat.append([d.get(n,0) for n in name_order])
        x1 = np.linalg.lstsq(A1_mat, b1, rcond=None)[0]

        # get target result
        target_index = name_order.index(TARGET)
        result = (x0[target_index], x1[target_index])

        # lstsq result is float, round to nearest int
        return ",".join(map(str, map(round, result)))



    # Initial naive approach which works for part 1

    # keep looping until solved
    known = {}
    to_check = data.splitlines()
    while to_check:
        new_to_check = []
        num_solved = 0
        for line in to_check:
            if not solve_line(line, known):
                new_to_check.append(line)
            else:
                num_solved += 1
        to_check = new_to_check
        if TARGET in known:
            break
        if num_solved == 0:
            break
    
    if TARGET not in known:
        pass
    return ",".join(map(str, known[TARGET]))


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == '10185,13797'


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == '10044,11358'

def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == '10292,14807'


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()