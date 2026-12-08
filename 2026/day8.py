def parse_input(file_name: str) -> tuple[str, int, int]:
    seed: str = ""
    start: int = 0
    length: int = 0
    with open(file_name, 'r') as f:
        for line in f.readlines():
            if line.startswith("Seed: "):
                seed = line[:-1].lstrip("Seed: ")
            elif line.startswith("Password start: "):
                start = int(line[:-1].lstrip("Password start: "))
            elif line.startswith("Password length: "):
                length = int(line[:-1].lstrip("Password length: "))
    return (seed, start, length)

def find_step(seed: str, idx: int, max_steps: int) -> int:
    k = max_steps
    while len(seed) + k * (k - 1) // 2 > idx:
        k -= 1
    return k

def find(seed: str, idx: int, max_steps: int) -> str:
    step = max_steps
    while idx >= len(seed):
        step = find_step(seed, idx, step)
        prev_len = len(seed) + step * (step - 1) // 2
        idx = (step - 1) + step - (idx - prev_len + 1)
    return seed[idx]

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    seed, start, length = parse_input(input_file)

    password: str = seed
    step: int = 1
    while len(password) < start + length:
        password += "".join(reversed(password[step - 1: 2*step - 1]))
        step += 1

    print(password[start - 1: start - 1 + length])

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    seed, start, length = parse_input(input_file)
    start += 100000000000000

    max_steps = 1
    curr_length = len(seed)
    while curr_length + max_steps <= start + length - 1:
        curr_length = curr_length + max_steps
        max_steps += 1

    res = ""
    for idx in range(start, start + length):
        # print(idx - 1)
        ch = find(seed, idx - 1, max_steps)
        # print(ch)
        res += ch
    print(res)

