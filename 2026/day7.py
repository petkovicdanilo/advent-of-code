from enum import Enum
from typing import cast

def parse_input(file_name: str) -> dict[str, Instruction]:
    res: dict[str, Instruction] = dict()
    with open(file_name, 'r') as f:
        for line in f.readlines():
            parts = line[:-1].split(" ")
            id = parts[0]
            location: Location | None = None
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
            res[id] = Instruction(location, args)
    return res

def parse_position(s: str) -> tuple[int, int]:
    x, y = s.split(",")
    return (int(x), int(y))

class Location(Enum):
    COORDINATES = 1
    RELATIVE = 2
    BETWEEN = 3

class Instruction:
    def __init__(self, location: Location, args: object):
        self.location: Location = location
        self.args: object = args

def get_position(
        input: dict[str, Instruction],
        target_id: str,
        memo: dict[str, tuple[int, int]]) -> tuple[int, int]:
    if memo.get(target_id) is not None:
        return memo[target_id]

    instruction = input[target_id]

    pos = None
    if instruction.location == Location.COORDINATES:
        pos = cast(tuple[int, int], instruction.args)
    elif instruction.location == Location.RELATIVE:
        d_pos, id = cast(tuple[tuple[int, int], str], instruction.args)
        rel_pos = get_position(input, id, memo)
        pos = (rel_pos[0] + d_pos[0], rel_pos[1] + d_pos[1])
    else:
        id1, id2 = cast(tuple[str, str], instruction.args)
        pos1 = get_position(input, id1, memo)
        pos2 = get_position(input, id2, memo)
        pos = ((pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2)

    memo[target_id] = pos
    return pos


def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    input = parse_input(input_file)
    memo: dict[str, tuple[int, int]] = dict()
    pos = get_position(input, "SHOVEL", memo)
    print("{},{}".format(pos[0], pos[1]))

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    _ = parse_input(input_file)
    pass
