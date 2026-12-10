import copy
from collections import deque
import heapq

class Input:
    def __init__(self, mat: list[list[str]]):
        self.mat: list[list[str]] = mat

        self.start_positions: list[tuple[int, int]] = list()
        for r, row in enumerate(self.mat):
            for c, ch in enumerate(row):
                if ch == "@":
                    self.start_positions.append((r, c))
                    self.mat[r][c] = "."

def parse_input(file_name: str) -> list[Input]:
    res: list[Input] = []
    with open(file_name, 'r') as f:
        mat: list[list[str]] = list()
        for line in f.readlines():
            if line[:-1] == "":
                input = Input(copy.deepcopy(mat))
                res.append(input)
                mat = list()
                continue
            mat.append(list(ch for ch in line[:-1]))
        input = Input(copy.deepcopy(mat))
        res.append(input)
    return res

def calc_dist_map(mat: list[list[str]], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    q: deque[tuple[tuple[int, int], int]] = deque()
    dist_map: dict[tuple[int, int], int] = dict()
    visited: set[tuple[int, int]] = set()

    q.append((start, 0))
    dist_map[start] = 0
    visited.add(start)

    while q:
        (r, c), dist = q.popleft()

        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            nr, nc = r + dr, c + dc
            if mat[nr][nc] == "#":
                continue

            if (nr, nc) in visited:
                continue

            q.append(((nr, nc), dist + 1))
            dist_map[(nr, nc)] = dist + 1
            visited.add((nr, nc))

    return dist_map

class PriorityQueueEntry:
    def __init__(self, robots: list[tuple[int, tuple[int, int]]], curr_dist: int):
        self.robots: list[tuple[int, tuple[int, int]]] = robots
        self.curr_dist: int = curr_dist

    def __lt__(self, other: PriorityQueueEntry):
        self_max = max(d for d, _ in self.robots)
        other_max = max(d for d, _ in other.robots)
        return ((self.curr_dist + self_max, self_max, self.curr_dist) <
                (other.curr_dist + other_max, other_max, other.curr_dist))

def a_star(
        mat: list[list[str]],
        starts: list[tuple[int, int]],
        target_dist_map: dict[tuple[int, int], int]) -> int:

    q: list[PriorityQueueEntry] = list()

    robots: list[tuple[int, tuple[int, int]]] = list()
    for start in starts:
        robots.append((target_dist_map[start], start))

    dist_map = dict()
    dist_map[tuple(starts)] = 0

    q.append(PriorityQueueEntry(robots, 0))

    while q:
        pq_entry = heapq.heappop(q)
        # print([r for r in pq_entry.robots])
        dist = pq_entry.curr_dist

        if all(mat[r][c] == "S" for _, (r, c) in pq_entry.robots):
            return dist

        state = tuple(r[1] for r in pq_entry.robots)
        if dist > dist_map[state]:
            continue

        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            new_robots: list[tuple[int, tuple[int, int]]] = list()

            for robot in pq_entry.robots:
                _, (r, c) = robot

                nr, nc = r + dr, c + dc
                if mat[nr][nc] == "#":
                    # no move
                    nr, nc = r, c

                new_robots.append((target_dist_map[(nr, nc)], (nr, nc)))

            new_dist = dist + 1

            new_robot_state = tuple(nr[1] for nr in new_robots)
            if new_dist < dist_map.get(new_robot_state, 1 << 32):
                dist_map[new_robot_state] = new_dist
                heapq.heappush(q, PriorityQueueEntry(new_robots, dist + 1))

    return 0

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    inputs = parse_input(input_file)

    res = 1
    for input in inputs:
        dist_map: dict[tuple[int, int], int] = dict()
        for start in input.start_positions:
            dist_map.update(calc_dist_map(input.mat, start))

        input_res = 0
        for r, row in enumerate(input.mat):
            for c, ch in enumerate(row):
                if ch == "S":
                    input_res += dist_map[(r, c)]

        res *= input_res

    print(res)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    inputs = parse_input(input_file)

    res = 1
    for input in inputs:
        target_dist_map: dict[tuple[int, int], int] = dict()
        for r, row in enumerate(input.mat):
            for c, ch in enumerate(row):
                if ch != "S":
                    continue
                target_dist_map.update(calc_dist_map(input.mat, (r, c)))
        input_res = a_star(input.mat, input.start_positions, target_dist_map)
        # print(input_res)
        res *= input_res

    print(res)
