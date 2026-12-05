from collections import deque
from enum import Enum

def parse_input(file_name: str) -> list[Button]:
    res: list[Button] = []
    with open(file_name, 'r') as f:
        parts = f.read()[:-1].split(" ")
        for part in parts:
            if part[0] != "[" or part[-1] != "]":
                raise Exception("Invalid input")
            # print(part[1:-1])
            button = parse_button(part[1:-1])
            res.append(button)
    return res

class Action(Enum):
    TYPE = 1
    MUL = 2
    DIV = 3
    REPLACE = 4
    OCT = 5
    BKSP = 6

class Button:
    def __init__(self, action: Action, vals: list[int]):
        self.action: Action = action
        self.vals: list[int] = vals

    def press(self, screen_value: int) -> int:
        if self.action == Action.TYPE:
            return screen_value * 10 + self.vals[0]
        elif self.action == Action.MUL:
            return screen_value * self.vals[0]
        elif self.action == Action.DIV:
            return screen_value // self.vals[0]
        elif self.action == Action.REPLACE:
            new_val_str: str = str(screen_value)
            new_val_str = new_val_str.replace(str(self.vals[0]), str(self.vals[1]))
            return int(new_val_str)
        elif self.action == Action.OCT:
            new_val = str(oct(screen_value))[2:]
            return int(new_val)
        elif self.action == Action.BKSP:
            return screen_value // 10
        return 0

def parse_button(val: str) -> Button:
    if val == "oct":
        return Button(Action.OCT, [])
    elif val == "bksp":
        return Button(Action.BKSP, [])
    elif val.startswith("*"):
        return Button(Action.MUL, [int(val[1:])])
    elif val.startswith("/"):
        return Button(Action.DIV, [int(val[1:])])
    elif "->" in val:
        v1, v2 = val.split("->", 1)
        return Button(Action.REPLACE, [int(v1), int(v2)])
    else:
        return Button(Action.TYPE, [int(val)])

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    buttons = parse_input(input_file)

    max_presses = 3
    seen_values: set[int] = set()

    q: deque[tuple[int, int]] = deque()
    q.append((0, 0))
    seen_values.add(0)

    while len(q) != 0:
        (screen_value, presses) = q.popleft()
        if presses == max_presses:
            continue

        for button in buttons:
            new_screen_value = button.press(screen_value)
            if new_screen_value not in seen_values:
                seen_values.add(new_screen_value)
                q.append((new_screen_value, presses + 1))

    print(sum(seen_values))

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")
    buttons = parse_input(input_file)

    seen_values: set[int] = set()

    q: deque[int] = deque()
    q.append(0)
    seen_values.add(0)

    while len(q) != 0:
        screen_value = q.popleft()

        for button in buttons:
            new_screen_value = button.press(screen_value)
            if new_screen_value > 9999:
                continue
            if new_screen_value not in seen_values:
                seen_values.add(new_screen_value)
                q.append(new_screen_value)

    print(sum(seen_values))
