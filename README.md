# Advent of code

This repo contains my solutions for Advent of Code problems.

- [2019](2019/) - solved in `rust`
- [2024](2024/) - solved in `zig`
- [2025](2025/) - solved in `golang`
- [2026](2026/) - solved in `python`

## Running a solution

From the repository root, enter a directory for year:

```sh
cd <year>
nix develop
aoc 1 1 /path/to/input.txt
```

The command is `aoc DAY PART INPUT_FILE`. Where supported, pass solver-specific
options after `--`, for example `aoc 14 1 /path/to/example.txt -- --example`.
