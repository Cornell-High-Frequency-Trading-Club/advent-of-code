#include <fstream>
#include <iostream>
#include <string>

const std::string COLORS = "roygbv";

int main() {
    std::string program;
    std::ifstream("input.txt") >> program;

    int total = 0, pos = 0;  // start on red
    for (char c : program) {
        int next = COLORS.find(c);
        total += (next - pos + 5) % 6 + 1;  // steps forward to the next waypoint of that color
        pos = next;
    }
    std::cout << total << "\n";
}
