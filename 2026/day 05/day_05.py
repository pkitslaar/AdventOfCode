"""
Advent of Code 2026 - Day 05
Pieter Kitslaar
"""

EXAMPLE_DATA = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

def parse_operator(op_text):
    # Strip left [ and right ]
    stripped_op = op_text[1:-1]

    if stripped_op == "bksp":
        return ("backspace",)
    if stripped_op == "oct":
        return ("oct",)
    if stripped_op[0] == "*":
        return ("mul", stripped_op[1:])
    if stripped_op[0] == "/":
        return ("div", stripped_op[1:])
    if "->" in stripped_op:
        return ("replace", *[x.strip() for x in stripped_op.split("->")])
    else:
        return "append", stripped_op

def test_parse_operator():
    assert parse_operator("[bksp]") == ("backspace",)
    assert parse_operator("[*2]") == ("mul", "2")
    assert parse_operator("[/3]") == ("div", "3")
    assert parse_operator("[oct]") == ("oct",)
    assert parse_operator("[a->b]") == ("replace", "a", "b")
    assert parse_operator("[c]") == ("append", "c")
    assert parse_operator("[123]") == ("append", "123")
    assert parse_operator("[99->0]") == ("replace", "99", "0")
    assert parse_operator("[x->y]") == ("replace", "x", "y")

def process_op(v: int, op) -> int:
    v_str = str(v)
    if op[0] == "backspace":
        return int(v_str[:-1]) if len(v_str) > 1 else 0
    if op[0] == "oct":
        return int(oct(v)[2:])
    if op[0] == "mul":
        return v * int(op[1])
    if op[0] == "div":
        # rond division
        return v // int(op[1])
    if op[0] == "replace":
        return int(v_str.replace(op[1], op[2]))
    if op[0] == "append":
        return int(v_str + op[1])

def test_process_op():
    assert process_op(123, ("backspace",)) == 12
    assert process_op(123, ("mul", "2")) == 246
    assert process_op(123, ("div", "3")) == 41
    assert process_op(123, ("append", "4")) == 1234
    assert process_op(123, ("replace", "2", "9")) == 193
    assert process_op(123, ("oct",)) == 173
    assert process_op(173, ("oct",)) == 255
    assert process_op(0, ("backspace",)) == 0
    assert process_op(123, ("backspace",)) == 12

from itertools import product

def solve(data, part2=False):
    op_buttons = [parse_operator(x) for x in data.split()]

    result = 0
    unique_numbers = set()
    if not part2:
        # find all press combinations
        N_presses = 3
        for combo in product(op_buttons, repeat=N_presses):
            v = 0
            for op in combo:
                v = process_op(v, op)
                unique_numbers.add(v)
    else:
        to_try = set([0])
        while to_try:
            this_round = [*to_try]
            to_try = set()
            for v in this_round:
                for op in op_buttons:
                    r = process_op(v, op)
                    if len(str(r)) > 4:
                        r = v
                    if r not in unique_numbers:
                        to_try.add(r)
                    unique_numbers.add(r)

    return sum(unique_numbers)


def test_example():
    result = solve(EXAMPLE_DATA)
    print(f"example: {result}")
    assert result == 4268


def test_part1():
    result = solve(data())
    print("Part 1:", result)
    assert result == 14845


def test_example2():
    result = solve(EXAMPLE_DATA, part2=True)
    print(f"example 2: {result}")
    assert result == 35332647


def test_part2():
    result = solve(data(), part2=True)
    print("Part 2:", result)
    assert result == 42224328


from pathlib import Path

THIS_DIR = Path(__file__).parent


def data():
    with open(THIS_DIR / "input.txt") as f:
        return f.read()