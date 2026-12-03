#include <fstream>
#include <iostream>
#include <string>

std::string solve(const std::string& data) {
    return "";
}

int main() {
    std::ifstream f("input_day3.txt");
    std::string raw_data;
    std::getline(f, raw_data);

    std::cout << solve(raw_data) << std::endl;
    return 0;
}
