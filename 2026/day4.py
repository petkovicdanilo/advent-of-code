def parse_input(file_name: str) -> list[str]:
    ret: list[str] = list()
    with open(file_name, "r") as f:
        for line in f.readlines():
            ret.append(line[:-1])
    return ret

def solve(input: str) -> int:
    for interval in range(1, len(input) + 1):
        instructions = ["?"]*interval
        found = True
        for (i, ch) in enumerate(input[:interval]):
            idx = i % interval
            instructions[idx] = ch
        for (i, ch) in enumerate(input[interval:]):
            if ch == "?":
                continue
            idx = i % interval
            if instructions[idx] not in ("?", ch):
                found = False
                break
            instructions[idx] = ch
        if not found:
            continue
        # print("".join(instructions))
        return interval
    return len(input)

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    inputs = parse_input(input_file)

    res = 0
    for input in inputs:
        r = solve(input)
        # print(input, r)
        res += r
    print(res)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    inputs = parse_input(input_file)

    combined = "".join(inputs)
    # print(combined)
    res = solve(combined)
    print(res)
