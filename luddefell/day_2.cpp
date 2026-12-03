#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_map>
#include <vectors>


// claude converted the rest of the lines here I aint writing all that for an extra
std::unordered_map<char, std::unordered_map<char, int>> distance_maps_origins = {
    {'r', {{'r', 6}, {'v', 5}, {'b', 4}, {'g', 3}, {'y', 2}, {'o', 1}}},
    {'o', {{'o', 6}, {'r', 5}, {'v', 4}, {'b', 3}, {'g', 2}, {'y', 1}}},
    {'y', {{'y', 6}, {'o', 5}, {'r', 4}, {'v', 3}, {'b', 2}, {'g', 1}}},
    {'g', {{'g', 6}, {'y', 5}, {'o', 4}, {'r', 3}, {'v', 2}, {'b', 1}}},
    {'b', {{'b', 6}, {'g', 5}, {'y', 4}, {'o', 3}, {'r', 2}, {'v', 1}}},
    {'v', {{'v', 6}, {'b', 5}, {'g', 4}, {'y', 3}, {'o', 2}, {'r', 1}}},
};

std::unordered_map<char:vector<char>> orderings = {
    {'r', []
} 

std::string solve(const std::string& data) {
    // Preprocess
    char past = 'r';
    std::unordered_map<char, int> cache;
    std::string result = "";
    // in C++ below is syntatic sugar it translate to:
    // for (auto it = data.begin(); it !+ data.end(); ++it) {char entry = *it}
    for (char entry : data) {
        cache[entry]++;
    }
    for (int i = 0; i < data.length(); i++) {
        std::unordered_map<char, int> i_dict = distance_maps_orgins[past]
    }



    // Calculate Distance
    return '';
}

int main() {
    std::ifstream f("input_day2.txt");
    std::string raw_data;
    std::getline(f, raw_data);

    std::cout << solve(raw_data) << std::endl;
    return 0;
}
