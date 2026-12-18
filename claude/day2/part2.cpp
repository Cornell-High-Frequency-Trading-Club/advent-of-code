#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>

const std::string COLORS = "roygbv";

// Taking the farthest move every time means: use up a color before leaving it
// (same color = 6), then step back to the previous color (5). From red that
// gives the order r, v, b, g, y, o.
const std::string BEST_ORDER = "rvbgyo";

int main() {
    std::string program;
    std::ifstream("input.txt") >> program;

    std::sort(program.begin(), program.end(),
              [](char a, char b) { return BEST_ORDER.find(a) < BEST_ORDER.find(b); });

    int total = 0, pos = 0;  // start on red
    for (char c : program) {
        int next = COLORS.find(c);
        total += (next - pos + 5) % 6 + 1;
        pos = next;
    }
    std::cout << total << "\n";
}
