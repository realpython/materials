// The squares of the odd numbers below five, written the long way around.
// Compile with: g++ -std=c++11 -o odd_squares odd_squares.cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> odd_squares;
    for (int ii = 0; ii < 5; ++ii) {
        if (ii % 2) {
            odd_squares.push_back(ii * ii);
        }
    }

    for (int square : odd_squares) {
        std::cout << square << " ";
    }
    std::cout << "\n";
    return 0;
}
