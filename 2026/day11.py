def parse_input(file_name: str) -> list[Instruction]:
    res: list[Instruction] = []
    with open(file_name, 'r') as f:
        for line in f.readlines():
            res.append(Instruction(line[:-1]))
    return res

class Instruction:
    def __init__(self, line: str):
        line = line[6:]
        # print("parsing", line)
        parts = line.split(" ")
        self.acc_sign: int = 1
        self.other: int = 0
        self.condition: Condition | None = None
        if parts[0] == "acc":
            self.acc_sign = 1
        else:
            other = int(parts[0])
            self.other = other

        sign = parts[1]

        if parts[2] == "acc":
            if sign == "+":
                self.acc_sign = 1
            else:
                self.acc_sign = -1
        else:
            other = int(parts[2])
            if sign == "+":
                self.other = other
            else:
                self.other = -other

        if len(parts) > 3:
            self.condition = Condition(" ".join(parts[3:]))

    def evaluate(self, acc: int) -> int:
        if self.condition is not None and not self.condition.evaluate(acc):
            return acc

        return acc * self.acc_sign + self.other

    def reverse_evaluate(self, new_acc_intervals: IntervalSet) -> IntervalSet:
        domain = IntervalSet([(MIN, MAX)])
        inverse_intervals: list[tuple[int, int]] = list()

        for start, end in new_acc_intervals.intervals:
            old_start = (start - self.other) * self.acc_sign
            old_end = (end - self.other) * self.acc_sign
            inverse_intervals.append(interval_from(old_start, old_end))

        inverse = IntervalSet(inverse_intervals)

        if self.condition is None:
            return domain & inverse

        res: list[tuple[int, int]] = list()
        for (start, end, is_satisfied) in self.condition.reverse_evaluate():
            candidates = IntervalSet([(start, end)])
            if is_satisfied:
                candidates = inverse & candidates
            else:
                candidates = new_acc_intervals & candidates

            res.extend(candidates.intervals)

        # print(res)
        return IntervalSet(res)

MAX = 1 << 64
MIN = -MAX

def interval_from(a: int, b: int) -> tuple[int, int]:
    s = sorted([a, b])
    return (s[0], s[1])

class Condition:
    def __init__(self, line: str):
        # print("parsing condition", line)
        parts = line.split(" ")
        # parts[0] is `if`, skip it
        # parts[1] is `acc`, skip it

        self.sign: str = parts[2]
        self.other: int = int(parts[3])

    def evaluate(self, acc: int) -> bool:
        if self.sign == ">":
            return acc > self.other
        return acc < self.other

    def reverse_evaluate(self) -> list[tuple[int, int, bool]]:
        res: list[tuple[int, int, bool]] = list()

        if self.sign == ">":
            res.append((MIN, self.other, False))
            res.append((self.other + 1, MAX, True))
        else:
            res.append((MIN, self.other - 1, True))
            res.append((self.other, MAX, False))

        # print(res)
        return res

class IntervalSet:
    def __init__(self, intervals: list[tuple[int, int]]):
        self.intervals: list[tuple[int, int]] = IntervalSet._normalize(intervals)

    @staticmethod
    def _normalize(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
        if not intervals:
            return []

        intervals = sorted(intervals)
        result = [intervals[0]]

        for start, end in intervals[1:]:
            prev_start, prev_end = result[-1]

            if start <= prev_end + 1:
                result[-1] = (prev_start, max(prev_end, end))
            else:
                result.append((start, end))

        return result

    def __and__(self, other: IntervalSet) -> IntervalSet:
        result: list[tuple[int, int]] = []

        i = 0
        j = 0

        while i < len(self.intervals) and j < len(other.intervals):
            a_start, a_end = self.intervals[i]
            b_start, b_end = other.intervals[j]

            start = max(a_start, b_start)
            end = min(a_end, b_end)

            if start <= end:
                result.append((start, end))

            if a_end < b_end:
                i += 1
            else:
                j += 1

        return IntervalSet(result)
    
    def normalize(self):
        self.intervals = IntervalSet._normalize(self.intervals)

    def len(self):
        res = 0
        for interval in self.intervals:
            res += interval[1] - interval[0] + 1
        return res

def part1(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")

    instructions = parse_input(input_file)

    acc = 2026
    for i in instructions:
        acc = i.evaluate(acc)
    print(acc)

def part2(input_file: str, args: list[str]) -> None:
    if args:
        raise ValueError(f"Unexpected solver argument: {args[0]}")

    instructions = parse_input(input_file)

    curr_intervals = IntervalSet([(2026, 2026)])
    for instruction in reversed(instructions):
        curr_intervals = instruction.reverse_evaluate(curr_intervals)

    # print(curr_intervals.intervals)
    print(curr_intervals.len())
