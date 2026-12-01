def parse_input(file_name: str) -> list[int]:
    res: list[int] = []
    with open(file_name, 'r') as f:
        for line in f.readlines():
            res.append(int(line))
    return res

def _sort(input: list[int], ascending: bool) -> list[tuple[int, int]]:
    count_dict: dict[int, int] = {}
    for id in input:
        count = count_dict.get(id, 0)
        count_dict[id] = count + 1

    return list(sorted(count_dict.items(), key=lambda el: el[1], reverse=not ascending))

def solve_part_one(input: list[int]):
    sorted_count = _sort(input, False)
    res = 1
    for id, _ in sorted_count[:3]:
        res *= id

    print(res)

def solve_part_two(input: list[int]):
    sorted_count = _sort(input, True)
    res = 1
    for id, _ in sorted_count[:3]:
        res *= id

    print(res)

if __name__ == "__main__":
    input = parse_input("example.txt")
    # input = parse_input("input.txt")
    solve_part_one(input)
    solve_part_two(input)
