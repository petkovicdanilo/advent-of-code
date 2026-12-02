const std = @import("std");
const day1 = @import("day1.zig");
const day2 = @import("day2.zig");
const day3 = @import("day3.zig");
const day4 = @import("day4.zig");
const day5 = @import("day5.zig");
const day6 = @import("day6.zig");
const day7 = @import("day7.zig");
const day8 = @import("day8.zig");
const day9 = @import("day9.zig");
const day10 = @import("day10.zig");
const day11 = @import("day11.zig");
const day12 = @import("day12.zig");
const day13 = @import("day13.zig");
const day14 = @import("day14.zig");
const day15 = @import("day15.zig");
const day16 = @import("day16.zig");
const day17 = @import("day17.zig");
const day18 = @import("day18.zig");
const day19 = @import("day19.zig");
const day20 = @import("day20.zig");
const day21 = @import("day21.zig");
const day22 = @import("day22.zig");
const day23 = @import("day23.zig");
const day24 = @import("day24.zig");
const day25 = @import("day25.zig");

const Solver = *const fn ([]const u8, []const []const u8) anyerror!void;
const solvers = [_][2]?Solver{
    .{ &day1.solvePartOne, &day1.solvePartTwo },
    .{ &day2.solvePartOne, &day2.solvePartTwo },
    .{ &day3.solvePartOne, &day3.solvePartTwo },
    .{ &day4.solvePartOne, &day4.solvePartTwo },
    .{ &day5.solvePartOne, &day5.solvePartTwo },
    .{ &day6.solvePartOne, &day6.solvePartTwo },
    .{ &day7.solvePartOne, &day7.solvePartTwo },
    .{ &day8.solvePartOne, &day8.solvePartTwo },
    .{ &day9.solvePartOne, &day9.solvePartTwo },
    .{ &day10.solvePartOne, &day10.solvePartTwo },
    .{ &day11.solvePartOne, &day11.solvePartTwo },
    .{ &day12.solvePartOne, &day12.solvePartTwo },
    .{ &day13.solvePartOne, &day13.solvePartTwo },
    .{ &day14.solvePartOne, &day14.solvePartTwo },
    .{ &day15.solvePartOne, &day15.solvePartTwo },
    .{ &day16.solvePartOne, &day16.solvePartTwo },
    .{ &day17.solvePartOne, &day17.solvePartTwo },
    .{ &day18.solvePartOne, &day18.solvePartTwo },
    .{ &day19.solvePartOne, &day19.solvePartTwo },
    .{ &day20.solvePartOne, &day20.solvePartTwo },
    .{ &day21.solvePartOne, &day21.solvePartTwo },
    .{ &day22.solvePartOne, &day22.solvePartTwo },
    .{ &day23.solvePartOne, &day23.solvePartTwo },
    .{ &day24.solvePartOne, &day24.solvePartTwo },
    .{ &day25.solvePartOne, null },
};

pub fn main() !void {
    const allocator = std.heap.page_allocator;
    const argv = try std.process.argsAlloc(allocator);
    defer std.process.argsFree(allocator, argv);

    if (argv.len < 4) {
        std.debug.print("Usage: aoc DAY PART INPUT_FILE [-- SOLVER_ARGS...]\n", .{});
        return error.InvalidArguments;
    }

    const day = try std.fmt.parseInt(usize, argv[1], 10);
    const part = try std.fmt.parseInt(usize, argv[2], 10);
    if (day < 1 or day > solvers.len or part < 1 or part > 2) {
        return error.InvalidDayOrPart;
    }

    const solver = solvers[day - 1][part - 1] orelse return error.InvalidDayOrPart;
    const args = try allocator.alloc([]const u8, argv.len - 4);
    defer allocator.free(args);
    for (argv[4..], 0..) |arg, index| args[index] = arg;
    try solver(argv[3], args);
}
