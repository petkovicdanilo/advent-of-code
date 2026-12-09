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

def explore_part2(
        input: list[list[str]],
        curr: tuple[int, int],
        origin_dir: Direction,
        visited: set[tuple[int, int]],
        stop: tuple[int, int]
) -> bool:
    visited.add(curr)
    (r, c) = curr
    # print("checking", input[r][c], "at", curr)

    # for _, row in enumerate(input):
    #     for _, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    # import random
    # if random.random() > 0.8:
    #     print(len(visited))

    # fail early if we have any position
    # that has no possibilities in this configuration
    for rr, row in enumerate(input):
        for cc, ch in enumerate(row):
            if ch != ".":
                continue
            possible_tiles = find_possible_tiles(input, rr, cc)
            if len(possible_tiles) == 0:
                visited.remove(curr)
                return False

    if (r, c) == stop:
        rows = len(input)
        cols = len(input[0])
        if len(visited) == rows * cols:
            visited.remove(curr)
            return True
        visited.remove(curr)
        return False

    if input[r][c] != ".":
        tile = input[r][c]
        next_dir = next(iter(tile_connection_map[tile] - set({origin_dir})))
        (dr, dc) = next_dir.get_diff()
        (new_r, new_c) = (r + dr, c + dc)
        # print("next is", input[new_r][new_c], "at", (new_r, new_c))

        if (new_r, new_c) not in visited:
            found: bool = explore_part2(
                input, (new_r, new_c), next_dir.reverse(), visited, stop)
            visited.remove(curr)
            return found

        visited.remove(curr)
        return False

    possible_tiles = find_possible_tiles(input, curr[0], curr[1])

    if len(possible_tiles) == 0:
        # print("no next")
        visited.remove(curr)
        return False

    for tile in possible_tiles:
        input[r][c] = tile
        # print("trying", curr, "to be", tile)
        next_dir = next(iter(tile_connection_map[tile] - set({origin_dir})))
        (dr, dc) = next_dir.get_diff()
        (new_r, new_c) = (r + dr, c + dc)
        # print("next is", input[new_r][new_c], "at", (new_r, new_c))

        if (new_r, new_c) not in visited:
            found = explore_part2(
                input, (new_r, new_c), next_dir.reverse(), visited, stop)
            if found:
                visited.remove(curr)
                # don't reset it if we have found the correct tile for this position.
                return True
        input[r][c] = "."

    visited.remove(curr)
    return False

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

    explore_part1(input)

    start = (0, 1)
    dir = Direction.LEFT
    visited: set[tuple[int, int]] = set()
    visited.add(start)

    for r, row in enumerate(input):
        for c, ch in enumerate(row):
            if ch == "#":
                visited.add((r, c))

    _ = explore_part2(input, start, dir, visited, (0, 0))

    # for r, row in enumerate(input):
    #     for c, ch in enumerate(row):
    #         print(ch, end="")
    #     print()

    res = calculate_cost(input)
    print(res)
