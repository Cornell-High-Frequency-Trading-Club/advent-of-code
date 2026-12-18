use std::fs;

const COLORS: &str = "roygbv";

fn main() {
    let program = fs::read_to_string("input.txt").unwrap();

    let (mut total, mut pos) = (0, 0); // start on red
    for c in program.trim().chars() {
        let next = COLORS.find(c).unwrap();
        total += (next + 5 - pos) % 6 + 1; // steps forward to the next waypoint of that color
        pos = next;
    }
    println!("{}", total);
}
