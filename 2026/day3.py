def parse_input(file_name: str) -> set[tuple[int, int]]:
    positions: set[tuple[int, int]] = set()
    with open(file_name, "r") as f:
        for (row, line) in enumerate(f.readlines()):
            for (col, ch) in enumerate(line[:-1]):
                if ch == "#":
                    positions.add((row, col))
    return positions

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    positions = sorted(parse_input(input_file))

    count = 0
    for (i, pos1) in enumerate(positions[:-1]):
        for pos2 in positions[i+1:]:
            if pos1[0] != pos2[0]:
                continue
            dim = abs(pos1[1] - pos2[1])
            if ((pos1[0] + dim, pos1[1]) not in positions or
                (pos2[0] + dim, pos2[1]) not in positions):
                continue
            # print((pos1, pos2))
            count += 1

    print(count)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    positions = sorted(parse_input(input_file))

    count = 0
    for (i, pos1) in enumerate(positions[:-1]):
        for pos2 in positions[i+1:]:
            dx = pos2[0] - pos1[0]
            dy = pos2[1] - pos1[1]
            # print("(dx, dy) = ", (dx, dy))
            pos3 = (pos2[0] + dy, pos2[1] - dx)
            pos4 = (pos3[0] - dx, pos3[1] - dy)
            if pos3 not in positions or pos4 not in positions:
                continue
            # print("pos = ", (pos1, pos2, pos3, pos4))
            count += 1

    print(count//2)
