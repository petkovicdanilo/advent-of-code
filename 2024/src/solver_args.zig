const std = @import("std");

pub fn requireNone(args: []const []const u8) !void {
    if (args.len != 0) {
        std.debug.print("Unexpected solver argument: {s}\n", .{args[0]});
        return error.InvalidSolverArgument;
    }
}

pub fn example(args: []const []const u8) !bool {
    if (args.len == 0) return false;
    if (args.len == 1 and std.mem.eql(u8, args[0], "--example")) return true;
    std.debug.print("Unexpected solver argument: {s}\n", .{args[0]});
    return error.InvalidSolverArgument;
}
