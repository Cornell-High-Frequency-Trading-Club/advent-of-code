#include <algorithm>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>

int main() {
    std::ifstream in("input.txt");
    std::map<long long, int> counts;
    long long id;
    while (in >> id) counts[id]++;

    // least common first
    std::vector<std::pair<long long, int>> entries(counts.begin(), counts.end());
    std::sort(entries.begin(), entries.end(),
              [](auto& a, auto& b) { return a.second < b.second; });

    std::cout << entries[0].first * entries[1].first * entries[2].first << "\n";
}
