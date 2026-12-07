from __future__ import annotations

from enum import Enum
from typing import cast

from z3 import Or, RatNumRef, Real, Solver, sat, unsat

def parse_input(file_name: str) -> list[Instruction]:
    res: list[Instruction] = []
    with open(file_name, 'r') as f:
        for line in f:
            parts = line.strip().split()
            id = parts[0]
            location: Location
            args: object = None
            # parts[1] is `is`, so we skip it 
            if parts[2] == "at":
                pos = parse_position(parts[3])
                location = Location.COORDINATES
                args = pos
            elif parts[2] == "between":
                id1 = parts[3]
                # parts[4] is `and`, so we skip it
                id2 = parts[5]
                location = Location.BETWEEN
                args = (id1, id2)
            else:
                pos = parse_position(parts[2])
                # parts[3] is `from`, so we skip it
                id1 = parts[4]
                location = Location.RELATIVE
                args = (pos, id1)
            res.append(Instruction(id, location, args))
    return res

def parse_position(s: str) -> tuple[int, int]:
    x, y = s.split(",")
    return (int(x), int(y))

class Location(Enum):
    COORDINATES = 1
    RELATIVE = 2
    BETWEEN = 3

class Instruction:
    def __init__(self, id: str, location: Location, args: object):
        self.id: str = id
        self.location: Location = location
        self.args: object = args

def get_position(instructions: list[Instruction], target_id: str) -> tuple[int, int]:
    s = Solver()
    for instruction in instructions:
        left_id_x = Real(instruction.id + "x")
        left_id_y = Real(instruction.id + "y")
        if instruction.location == Location.COORDINATES:
            pos = cast(tuple[int, int], instruction.args)
            s.add(left_id_x == pos[0])
            s.add(left_id_y == pos[1])
        elif instruction.location == Location.RELATIVE:
            d_pos, right_id = cast(tuple[tuple[int, int], str], instruction.args)
            right_id_x = Real(right_id + "x")
            right_id_y = Real(right_id + "y")
            s.add(left_id_x == right_id_x + d_pos[0])
            s.add(left_id_y == right_id_y + d_pos[1])
        else:
            right_id1, right_id2 = cast(tuple[str, str], instruction.args)
            right_id1_x = Real(right_id1 + "x")
            right_id1_y = Real(right_id1 + "y")
            right_id2_x = Real(right_id2 + "x")
            right_id2_y = Real(right_id2 + "y")
            s.add(2 * left_id_x == right_id1_x + right_id2_x)
            s.add(2 * left_id_y == right_id1_y + right_id2_y)

    if s.check() != sat:
        raise ValueError("Position instructions are inconsistent or could not be solved")

    target_id_x = Real(target_id + "x")
    target_id_y = Real(target_id + "y")
    model = s.model()
    x = model.eval(target_id_x, model_completion=True)
    y = model.eval(target_id_y, model_completion=True)
    if not isinstance(x, RatNumRef) or not isinstance(y, RatNumRef):
        raise TypeError(f"Position for {target_id} is not rational")

    s.add(Or(target_id_x != x, target_id_y != y))
    if s.check() != unsat:
        raise ValueError(f"Position for {target_id} is not uniquely determined")
    if x.denominator_as_long() != 1 or y.denominator_as_long() != 1:
        raise ValueError(f"Position for {target_id} is not integral")
    return (x.numerator_as_long(), y.numerator_as_long())

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    instructions = parse_input(input_file)
    pos = get_position(instructions, "SHOVEL")
    print(f"{pos[0]},{pos[1]}")

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    instructions = parse_input(input_file)
    pos = get_position(instructions, "X")
    print(f"{pos[0]},{pos[1]}")
