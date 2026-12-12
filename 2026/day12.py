from collections import defaultdict, deque
from enum import Enum
from dataclasses import dataclass
import sys

class ParsingState(Enum):
    ROOM = 0
    RECURSIVE = 1
    MUNDANE = 2

type Schema = list[list[str]]

def parse_input(file_name: str) -> dict[str, Room]:
    res: dict[str, Room] = dict()
    with open(file_name, 'r') as f:
        input = f.read()

        for part in input.split("\n\n\n"):
            parsing_state: ParsingState = ParsingState.ROOM
            room = ""
            recursive: Schema = list()
            mundane: Schema = list()

            for line in part.split("\n"):
                if line == "":
                    parsing_state = ParsingState((parsing_state.value + 1) % 3)
                    continue

                if line.startswith("Room ") and parsing_state == ParsingState.ROOM:
                    if room:
                        res[room] = Room(recursive, mundane)
                    room = line[6]
                    continue

                if parsing_state == ParsingState.RECURSIVE:
                    recursive.append([ch for ch in line])
                else:
                    mundane.append([ch for ch in line])

            res[room] = Room(recursive, mundane)
    return res

@dataclass
class Room:
    recursive: Schema
    mundane: Schema

def print_schema(s: Schema):
    for row in s:
        for ch in row:
            print(ch, end="")
        print()

class Door(Enum):
    EAST = 0
    SOUTH = 1
    WEST = 2
    NORTH = 3

    def __lt__(self, other: Door):
        return self.value < other.value

def get_door_pos(door: Door, n: int) -> tuple[int, int]:
    last = n - 1
    mid = (n - 1) // 2

    pos = (0, 0)

    if door == Door.EAST:
        pos = (mid, last)
    elif door == Door.SOUTH:
        pos = (last, mid)
    elif door == Door.WEST:
        pos = (mid, 0)
    elif door == Door.NORTH:
        pos = (0, mid)
    
    return pos

def calc_door_distance(s: Schema) -> list[list[int | None]]:
    n = len(s)

    res: list[list[int | None]] = [[None] * 4 for _ in range(4)]
    for d in range(4):
        door = Door(d)
        # print("checking door", door)

        pos = get_door_pos(door, n)
        # print("pos", pos)
        dist_map = bfs(s, pos)
        # print("dist_map", dist_map)

        for other in range(4):
            other_pos = get_door_pos(Door(other), n)
            res[d][other] = dist_map.get(other_pos)

    return res

def bfs(s: Schema, start: tuple[int, int]) -> dict[tuple[int, int], int]:
    q: deque[tuple[int, int, int]] = deque()
    visited: set[tuple[int, int]] = set()

    q.append((start[0], start[1], 0))
    visited.add(start)

    n = len(s)
    res: dict[tuple[int, int], int] = dict()

    while q:
        r, c, dist = q.popleft()
        res[(r, c)] = dist

        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_r, new_c = r + dr, c + dc

            if new_r < 0 or new_r >= n or new_c < 0 or new_c >= n:
                continue

            if (new_r, new_c) in visited or s[new_r][new_c] == "#":
                continue

            q.append((new_r, new_c, dist + 1))
            visited.add((new_r, new_c))

    return res

def calc_room_distance(
        s: Schema,
        level: int, 
        memo: dict[tuple[str, int], list[list[int | None]]]) -> list[list[int | None]]:
    n = len(s)

    res: list[list[int | None]] = [[None] * 4 for _ in range(4)]
    for d in range(4):
        door = Door(d)
        start_pos = get_door_pos(door, n)
        dist_map = dijkstra(s, level, start_pos, door, memo)

        mid = n // 2
        outside = [
            (Door.WEST,  mid, n),
            (Door.NORTH,    n, mid),
            (Door.EAST, mid, -1),
            (Door.SOUTH,  -1, mid),
        ]

        for other in range(4):
            v = dist_map.get(outside[other])
            res[d][other] = None if v is None else v - 1

    return res

def dijkstra(
        s: Schema,
        level: int,
        start_pos: tuple[int, int],
        start_door: Door,
        memo: dict[tuple[str, int], list[list[int | None]]]) -> dict[tuple[Door, int, int], int]:
    n = len(s)

    # (dist, door, r, c)
    q: deque[tuple[int, Door, int, int]] = deque()
    dist_map: dict[tuple[Door, int, int], int] = defaultdict(lambda: sys.maxsize)

    q.append((0, start_door, start_pos[0], start_pos[1]))
    dist_map[(start_door, start_pos[0], start_pos[1])] = 0

    while q:
        dist, door, r, c = q.popleft()

        curr_room = s[r][c]

        for dr, dc, exit_door in [
            ( 0,  1, Door.EAST),
            ( 1,  0, Door.SOUTH),
            ( 0, -1, Door.WEST),
            (-1,  0, Door.NORTH)
        ]:
            next_r, next_c = r + dr, c + dc

            cost_to_exit = memo[(curr_room, level - 1)][door.value][exit_door.value]
            if cost_to_exit is None:
                continue
            new_dist = dist + cost_to_exit + 1

            other_side_enter_door = Door((exit_door.value + 2) % 4)
            
            if new_dist < dist_map[(other_side_enter_door, next_r, next_c)]:
                dist_map[(other_side_enter_door, next_r, next_c)] = new_dist
                if next_r < 0 or next_r >= n or next_c < 0 or next_c >= n:
                    # don't go further if this is the exit
                    continue
                q.append((new_dist, other_side_enter_door, next_r, next_c))

    return dist_map

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    rooms = parse_input(input_file)
    # print(rooms)

    memo: dict[tuple[str, int], list[list[int | None]]] = dict()
    for level in range(10):
        for room in rooms.keys():
            if level == 0:
                memo[(room, level)] = calc_door_distance(rooms[room].mundane)
                continue

            memo[(room, level)] = calc_room_distance(rooms[room].recursive, level, memo)

    # print(memo)
    print(memo[("T", 9)][Door.WEST.value][Door.EAST.value])
