from collections import defaultdict, deque
import math
from os import wait
import random

def parse_input(file_name: str) -> dict[int, list[int]]:
    res: dict[int, list[int]] = defaultdict(list)
    with open(file_name, 'r') as f:
        for line in f.readlines():
            node, neighbours = line.split("-", 1)
            node = int(node)
            neighbours = neighbours.split(",")
            for neighbour in neighbours:
                neighbour = int(neighbour)
                res[node].append(neighbour)
                res[neighbour].append(node)
    return res

def bfs(graph: dict[int, list[int]], start: int, dist: int) -> set[int]:
    q: deque[tuple[int, int]] = deque()
    res: set[int] = set()
    visited: set[int] = set()

    q.append((start, 0))
    visited.add(start)

    while len(q) != 0:
        (node, curr_dist) = q.popleft()

        if curr_dist == dist:
            res.add(node)
            continue

        for neighbour in graph[node]:
            if neighbour in visited:
                continue
            q.append((neighbour, curr_dist + 1))
            visited.add(neighbour)

    return res

def dist(graph: dict[int, list[int]], start: int, end: int) -> int:
    q: deque[tuple[int, int]] = deque()
    visited: set[int] = set()

    q.append((start, 0))
    visited.add(start)

    while len(q) != 0:
        (node, curr_dist) = q.popleft()

        if node == end:
            return curr_dist

        for neighbour in graph[node]:
            if neighbour in visited:
                continue
            q.append((neighbour, curr_dist + 1))
            visited.add(neighbour)

    return 0

def find_possible_positions(
        input: dict[int, list[int]],
        known_positions: dict[int, tuple[int, int]],
        target: int) -> set[tuple[int, int]]:
    ret: set[tuple[int, int]] | None = None

    for (node, pos) in known_positions.items():
        distance = dist(input, node, target)
        possible_positions: set[tuple[int, int]] = set()
        for d in range(distance + 1):
            for (dx, dy) in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
                new_pos = (pos[0] + d*dx, pos[1] + (distance - d)*dy)
                if new_pos[0] >= 0 and new_pos[1] >= 0:
                    possible_positions.add(new_pos)

        # print("possible = ", possible_positions)
        if ret is None:
            ret = possible_positions
        else:
            ret &= possible_positions

    if ret is None:
        return set()

    return ret

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    input = parse_input(input_file)

    dim = int(math.sqrt(len(input)))
    dist = 2 * (dim // 2)

    dist_set: set[int] = set(input.keys())

    for (node, neighbours) in input.items():
        if len(neighbours) != 2:
            continue

        tmp_dist_set = bfs(input, node, dist)
        dist_set &= tmp_dist_set

    print(next(iter(dist_set)))

def part2(input_file: str, args: list[str]) -> None:
    input = parse_input(input_file)

    known_positions: dict[int, tuple[int, int]]
    target: int = 0
    if "--example" in args:
        known_positions = {
            1: (11, 20),
            2: (10, 22),
            3: (12, 20),
        }
        target = 7
    else:
        known_positions = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
        target = 2026

    target_positions: set[tuple[int, int]] = find_possible_positions(
            input, known_positions, target)

    # pick random node to find its location and use it to find target
    # if we still have multiple options left.
    while len(target_positions) > 1:
        random_node = next(iter(known_positions.keys()))
        while random_node in known_positions.keys():
            random_node = random.choice(list(input.keys()))

        random_node_positions = find_possible_positions(
                input, known_positions, random_node)
        if len(random_node_positions) > 1:
            continue

        known_positions[random_node] = next(iter(random_node_positions))

        target_positions = find_possible_positions(
                input, known_positions, target)

    res = next(iter(target_positions))
    print("{},{}".format(res[0], res[1]))
