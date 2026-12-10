from collections import defaultdict
import copy
from enum import Enum
import sys

sys.setrecursionlimit(100000)

def parse_input(file_name: str) -> list[list[str]]:
    res: list[list[str]] = []
    with open(file_name, 'r') as f:
        for line in f.readlines():
            row: list[str] = []
            for ch in line[:-1]:
                row.append(ch)
            res.append(row)
    return res

class Direction(Enum):
    UP = 1
    DOWN = 2
    LEFT = 3
    RIGHT = 4

    def get_diff(self) -> tuple[int, int]:
        if self == Direction.UP:
            return (-1, 0)
        elif self == Direction.DOWN:
            return (1, 0)
        elif self == Direction.LEFT:
            return (0, -1)
        return (0, 1)

    def reverse(self) -> Direction:
        if self == Direction.UP:
            return Direction.DOWN
        elif self == Direction.DOWN:
            return Direction.UP
        elif self == Direction.LEFT:
            return Direction.RIGHT
        return Direction.LEFT

tile_connection_map: dict[str, set[Direction]] = dict({
    ".": set({Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT}),
    "#": set({}),
    "|": set({Direction.UP, Direction.DOWN}),
    "-": set({Direction.LEFT, Direction.RIGHT}),
    "F": set({Direction.DOWN, Direction.RIGHT}),
    "7": set({Direction.DOWN, Direction.LEFT}),
    "L": set({Direction.UP, Direction.RIGHT}),
    "J": set({Direction.UP, Direction.LEFT}),
})

def has_conflict(new_tile: str, dir: Direction, neighbour: str) -> bool:
    conn1 = dir in tile_connection_map[new_tile]
    conn2 = dir.reverse() in tile_connection_map[neighbour]
    if (conn1 and not conn2) or (not conn1 and conn2):
        return True
    return False

def find_possible_tiles(input: list[list[str]], r: int, c: int) -> set[str]:
    possible_tiles: set[str] = set(tile
                                   for tile in tile_connection_map.keys()
                                   if tile not in (".", "#"))
    for dir in [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]:
        (dr, dc) = dir.get_diff()
        new_r = r + dr
        new_c = c + dc

        new_tile = ""
        if in_bounds(input, (new_r, new_c)):
            new_tile = input[new_r][new_c]
        else:
            new_tile = "#"

        if new_tile == ".":
            continue

        to_remove: set[str] = set()
        for tile in possible_tiles:
            if has_conflict(new_tile, dir.reverse(), tile):
                to_remove.add(tile)
        possible_tiles -= to_remove

    return possible_tiles

def in_bounds(input: list[list[str]], pos: tuple[int, int]) -> bool:
    rows = len(input)
    cols = len(input[0])
    (r, c) = pos

    if r < 0 or r >= rows or c < 0 or c >= cols:
        return False

    return True

def get_tile_cost(tile: str) -> int:
    if tile == "." or tile == "#":
        return 0
    if tile == "|":
        return 2
    if tile == "-":
        return 3
    if tile == "F":
        return 5
    if tile == "7":
        return 7
    if tile == "L":
        return 11
    if tile == "J":
        return 13

    return 0

def calculate_cost(input: list[list[str]]) -> int:
    res = 0
    for r, row in enumerate(input):
        for c, ch in enumerate(row):
            tile_cost = get_tile_cost(ch)
            res += (1 + r + 1000 * c) * tile_cost
    return res

def explore_part1(input: list[list[str]]):
    rows = len(input)
    cols = len(input[0])

    input[0][0] = "F"
    input[0][cols - 1] = "7"
    input[rows - 1][0] = "L"
    input[rows - 1][cols - 1] = "J"

    explored_new = True

    while explored_new:
        explored_new = False

        for r, row in enumerate(input):
            for c, ch in enumerate(row):
                if ch != ".":
                    continue

                # print("checking possibilities for ", (new_r, new_c))
                possible_tiles = find_possible_tiles(input, r, c)
                if len(possible_tiles) != 1:
                    # print((new_r, new_c), possible_tiles)
                    continue

                tile = next(iter(possible_tiles))
                input[r][c] = tile
                explored_new = True

def explore(input: list[list[str]]) -> dict[tuple[int, int], set[str]]:
    ret: dict[tuple[int, int], set[str]] = dict()

    for r, row in enumerate(input):
        for c, ch in enumerate(row):
            if ch != ".":
                ret[(r, c)] = set({ch})
                continue

            possible_tiles = find_possible_tiles(input, r, c)
            ret[(r, c)] = possible_tiles

    return ret

def check_cycle(input: list[list[str]]) -> bool:
    rows = len(input)
    cols = len(input[0])

    positions = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if input[r][c] != "#"
    }

    if not positions:
        return False

    for r, c in positions:
        tile = input[r][c]

        if len(tile_connection_map[tile]) != 2:
            return False

        for direction in tile_connection_map[tile]:
            dr, dc = direction.get_diff()
            nr, nc = r + dr, c + dc

            if (nr, nc) not in positions:
                return False

            if direction.reverse() not in tile_connection_map[input[nr][nc]]:
                return False

    # Traverse and check if all tiles are visited
    start = next(iter(positions))
    visited = {start}
    queue = [start]

    while queue:
        r, c = queue.pop()

        for direction in tile_connection_map[input[r][c]]:
            dr, dc = direction.get_diff()
            neighbour = (r + dr, c + dc)

            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return visited == positions

def has_premature_cycle(
    input: list[list[str]],
    candidate_map: dict[tuple[int, int], set[str]]
) -> bool:

    visited: set[tuple[int, int]] = set()

    for pos, candidates in candidate_map.items():
        if len(candidates) != 1:
            continue

        r, c = pos
        tile = next(iter(candidates))

        if tile == "#":
            continue

        if pos in visited:
            continue

        stack = [pos]
        component: set[tuple[int, int]] = set()

        while stack:
            curr = stack.pop()

            if curr in component:
                continue

            component.add(curr)

            r, c = curr
            tile = next(iter(candidate_map[curr]))

            for direction in tile_connection_map[tile]:
                dr, dc = direction.get_diff()
                neighbour = (r + dr, c + dc)

                if not in_bounds(input, neighbour):
                    continue

                neighbour_candidates = candidate_map[neighbour]

                # We can only follow determined tiles.
                if len(neighbour_candidates) != 1:
                    continue

                neighbour_tile = next(iter(neighbour_candidates))

                if direction.reverse() in tile_connection_map[neighbour_tile]:
                    stack.append(neighbour)

        visited.update(component)

        # Count actual connections within this component.
        connections = 0

        for r, c in component:
            tile = next(iter(candidate_map[(r, c)]))

            for direction in tile_connection_map[tile]:
                dr, dc = direction.get_diff()
                neighbour = (r + dr, c + dc)

                if neighbour in component:
                    connections += 1

        connections //= 2

        if connections == len(component):
            # If there are other cells, this cycle cannot be extended.
            if len(component) < sum(
                1 for candidates in candidate_map.values()
                if "#" not in candidates
            ):
                return True

    return False

# remove some candidates that are not possible
def is_solution_reachable(input: list[list[str]], candidate_map: dict[tuple[int, int], set[str]]) -> bool:
    # check any two for conflicts
    found_to_remove = True

    while found_to_remove:
        to_remove: dict[tuple[int, int], set[str]] = defaultdict(set)
        found_to_remove = False

        for (r, c), poss in candidate_map.items():
            if len(poss) == 1:
                continue
            for dir in [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]:
                (dr, dc) = dir.get_diff()
                new_r = r + dr
                new_c = c + dc

                if in_bounds(input, (new_r, new_c)):
                    new_poss = candidate_map[(new_r, new_c)] - to_remove.get((new_r, new_c), set())
                else:
                    new_poss = set({"#"})

                for p in poss:
                    if all(has_conflict(p, dir, np) for np in new_poss):
                        to_remove[(r, c)].add(p)

        if not to_remove:
            continue

        found_to_remove = True
        for (r, c), poss in to_remove.items():
            candidate_map[(r, c)] -= poss

    return all(len(p) > 0 for p in candidate_map.values())

# total_calls = 0

def explore_part2(
        input: list[list[str]],
        candidate_map: dict[tuple[int, int], set[str]]) -> list[list[str]] | None:
    # global total_calls
    # total_calls += 1
    #
    # if total_calls % 10 == 0:
    #     unresolved_count = sum(
    #         1 for p in candidate_map.values() if len(p) > 1
    #     )
    #     print(
    #         f"Calls: {total_calls:,}, " +
    #         f"unresolved: {unresolved_count}"
    #     )
    
    if not is_solution_reachable(input, candidate_map):
        return None

    # decrease the search space
    if has_premature_cycle(input, candidate_map):
        return None

    unresolved = [
        (pos, candidates)
        for pos, candidates in candidate_map.items()
        if len(candidates) > 1
    ]

    if not unresolved:
        result = copy.deepcopy(input)
        for (r, c), candidates in candidate_map.items():
            result[r][c] = next(iter(candidates))

        if not check_cycle(result):
            return None

        return result

    # heuristic to prefer | and - as choices first.
    TILE_PRIORITY = {
        "|": 0,
        "-": 0,
        "F": 1,
        "7": 1,
        "L": 1,
        "J": 1,
    }

    (r, c), candidates = min(unresolved, key=lambda el: len(el[1]))
    for tile in sorted(candidates, key=lambda t: TILE_PRIORITY[t]):
        new_candidate_map = copy.deepcopy(candidate_map)
        new_candidate_map[(r, c)] = {tile}

        result = explore_part2(input, new_candidate_map)

        if result is not None:
            return result

    # for _, row in enumerate(candidate_map):
    #     for _, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    return None

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    input = parse_input(input_file)

    # for r, row in enumerate(input):
    #     for c, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    explore_part1(input)

    # for r, row in enumerate(input):
    #     for c, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    res = calculate_cost(input)
    print(res)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    input = parse_input(input_file)

    rows = len(input)
    cols = len(input[0])
    
    input[0][0] = "F"
    input[0][cols - 1] = "7"
    input[rows - 1][0] = "L"
    input[rows - 1][cols - 1] = "J"

    explore_part1(input)

    candidate_map = explore(input)
    input = explore_part2(input, candidate_map)
    if input is None:
        print("No solution found")
        return

    # for r, row in enumerate(input):
    #     for c, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    res = calculate_cost(input)
    print(res)
