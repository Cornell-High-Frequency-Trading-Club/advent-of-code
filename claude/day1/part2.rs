use std::collections::HashMap;
use std::fs;

fn main() {
    let input = fs::read_to_string("input.txt").unwrap();
    let mut counts: HashMap<i64, u32> = HashMap::new();
    for id in input.split_whitespace() {
        *counts.entry(id.parse().unwrap()).or_insert(0) += 1;
    }

    // least common first
    let mut entries: Vec<(i64, u32)> = counts.into_iter().collect();
    entries.sort_by(|a, b| a.1.cmp(&b.1));

    println!("{}", entries[0].0 * entries[1].0 * entries[2].0);
}
