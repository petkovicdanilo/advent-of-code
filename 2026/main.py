import importlib
import sys
from typing import Protocol, cast


class DayModule(Protocol):
    def part1(self, input_file: str, args: list[str]) -> None: ...
    def part2(self, input_file: str, args: list[str]) -> None: ...


def main() -> None:
    day = sys.argv[1]
    part = sys.argv[2]
    input_file = sys.argv[3]
    solver_args = sys.argv[4:]

    solution = cast(DayModule,
                    cast(object, importlib.import_module(f"day{day}.day{day}")))
    if part == "1":
        solution.part1(input_file, solver_args)
    elif part == "2":
        solution.part2(input_file, solver_args)
    else:
        raise ValueError(f"Invalid part: {part}")


if __name__ == "__main__":
    main()
