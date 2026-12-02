use std::env;
use anyhow::{Context, Result, bail};

mod computer;
mod day1;
mod day2;
mod day3;
mod day4;
mod day5;
mod day6;
mod day7;
mod day8;
mod day9;
mod day10;
mod day11;
mod day12;
mod day13;
mod day14;
mod day15;
mod day16;
mod day17;
mod day18;
mod day19;
mod day20;
mod day21;
mod day22;
mod day23;
mod day24;
mod day25;

use crate::day1::Day1;
use crate::day2::Day2;
use crate::day3::Day3;
use crate::day4::Day4;
use crate::day5::Day5;
use crate::day6::Day6;
use crate::day7::Day7;
use crate::day8::Day8;
use crate::day9::Day9;
use crate::day10::Day10;
use crate::day11::Day11;
use crate::day12::Day12;
use crate::day13::Day13;
use crate::day14::Day14;
use crate::day15::Day15;
use crate::day16::Day16;
use crate::day17::Day17;
use crate::day18::Day18;
use crate::day19::Day19;
use crate::day20::Day20;
use crate::day21::Day21;
use crate::day22::Day22;
use crate::day23::Day23;
use crate::day24::Day24;
use crate::day25::Day25;

trait Day {
    fn part1(&mut self, input_file: String, args: &[String]) -> Result<()>;
    fn part2(&mut self, input_file: String, args: &[String]) -> Result<()>;
}

fn reject_solver_args(args: &[String]) -> Result<()> {
    if let Some(arg) = args.first() {
        bail!("Unexpected solver argument: {arg}");
    }
    Ok(())
}

fn example_option(args: &[String]) -> Result<bool> {
    match args {
        [] => Ok(false),
        [arg] if arg == "--example" => Ok(true),
        _ => bail!("Expected no solver arguments or only --example"),
    }
}

fn get_day(n: i32) -> Result<Box<dyn Day>> {
    match n {
        1 => {
            return Ok(Box::new(Day1{}));
        },
        2 => {
            return Ok(Box::new(Day2{}));
        },
        3 => {
            return Ok(Box::new(Day3{}));
        },
        4 => {
            return Ok(Box::new(Day4{}));
        },
        5 => {
            return Ok(Box::new(Day5{}));
        },
        6 => {
            return Ok(Box::new(Day6{}));
        },
        7 => {
            return Ok(Box::new(Day7{}));
        },
        8 => {
            return Ok(Box::new(Day8{}));
        },
        9 => {
            return Ok(Box::new(Day9{}));
        },
        10 => {
            return Ok(Box::new(Day10{}));
        },
        11 => {
            return Ok(Box::new(Day11{}));
        },
        12 => {
            return Ok(Box::new(Day12{}));
        },
        13 => {
            return Ok(Box::new(Day13{}));
        },
        14 => {
            return Ok(Box::new(Day14{}));
        },
        15 => {
            return Ok(Box::new(Day15{}));
        },
        16 => {
            return Ok(Box::new(Day16{}));
        },
        17 => {
            return Ok(Box::new(Day17{}));
        },
        18 => {
            return Ok(Box::new(Day18{}));
        },
        19 => {
            return Ok(Box::new(Day19{}));
        },
        20 => {
            return Ok(Box::new(Day20{}));
        },
        21 => {
            return Ok(Box::new(Day21{}));
        },
        22 => {
            return Ok(Box::new(Day22{}));
        },
        23 => {
            return Ok(Box::new(Day23{}));
        },
        24 => {
            return Ok(Box::new(Day24{}));
        },
        25 => {
            return Ok(Box::new(Day25{}));
        },
        _ => {
            bail!("Unsupported day number")
        },
    }
}

fn main() -> Result<()> {
    let args: Vec<String> = env::args().collect();

    if args.len() < 4 {
        bail!("Not enough arguments");
    }

    let n = args[1].parse::<i32>().context("Day argument is not a number.")?;
    let part = args[2].parse::<i32>().context("Part argument is not a number.")?;
    let input_file = args[3].clone();

    let mut day = get_day(n)?;

    if part != 1 && part != 2 {
        bail!("Invalid argument for part");
    }

    let solver_args = &args[4..];

    if part == 1 {
        day.part1(input_file, solver_args)?;
        return Ok(());
    } else {
        day.part2(input_file, solver_args)?;
        return Ok(());
    }
}
