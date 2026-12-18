use std::fs;

const COLORS: &str = "roygbv";

// Taking the farthest move every time means: use up a color before leaving it
// (same color = 6), then step back to the previous color (5). From red that
// gives the order r, v, b, g, y, o.
const BEST_ORDER: &str = "rvbgyo";

fn main() {
    let input = fs::read_to_string("input.txt").unwrap();
    let mut program: Vec<char> = input.trim().chars().collect();
    program.sort_by_key(|&c| BEST_ORDER.find(c).unwrap());

    let (mut total, mut pos) = (0, 0); // start on red
    for c in program {
        let next = COLORS.find(c).unwrap();
        total += (next + 5 - pos) % 6 + 1;
        pos = next;
    }
    println!("{}", total);
}
