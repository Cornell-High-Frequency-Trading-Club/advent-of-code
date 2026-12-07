#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <math.h>


// This is grillo's solution but in cpp
int solve(const std::vector<std::string> & data) {
    int num_patterns = 0;
    for (std::size_t i = 0; i < data.size(); ++i) {
        for (std::size_t j = 0; j < data[0].size(); ++j) {
            if (data[i][j] == '#') {
                // data.size()-i is:
                // data[0]-j is:
                for (int k =  1; k< fmin(data.size()-i,data[0].size()-j);++k) {
                    // check normal
                    if ((data[i+k][j] == '#') && (data[i][j+k] == '#') 
                    && (data[i+k][j+k] == '#')){
                        num_patterns++;
                    }
                    // 2nd if statement here to check for rotations?
                        // (i,j) is topleft vertex
                        // similar check as normal but need 
                    if ()

                }
            }
        }
    }
    return num_patterns;
}

int main() {
    std::ifstream f("input_day3.txt");
    std::string raw_data;
    std::vector<std::string> vec;
    while (std::getline(f, raw_data)) {
        vec.push_back(raw_data);
    }
    solve(vec);
    std::cout << solve(vec) << std::endl;
    return 0;
}
