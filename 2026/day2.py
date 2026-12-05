def parse_input(file_name: str) -> list[str]:
    res: list[str] = []
    with open(file_name, 'r') as f:
        for line in f.readlines():
            for ch in line:
                if ch == "\n":
                    continue
                res.append(ch)
    return res

color_to_mod = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def distance(program: list[str]) -> int:
    curr_color_mod = 0
    dist = 0
    for color in program:
        new_color_mod = color_to_mod[color]
        x = None
        if new_color_mod > curr_color_mod:
            x = new_color_mod - curr_color_mod
        else:
            x = 6 + new_color_mod - curr_color_mod
        dist += x
        curr_color_mod = new_color_mod

    return dist

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    program = parse_input(input_file)
    res = distance(program)
    print(res)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    program = parse_input(input_file)
    program = sorted(program, key=lambda c: color_to_mod[c])
    count_map: dict[str, int] = {}
    for c in program:
        count = count_map.get(c, 0)
        count_map[c] = count + 1

    new_program: list[str] = []
    for next_c in ["r", "v", "b", "g", "y", "o"]:
        count = count_map.get(next_c, 0)
        if count == 0:
            continue
        new_program.extend(next_c for _ in range(count))
    # print(new_program)

    res = distance(new_program)
    print(res)
