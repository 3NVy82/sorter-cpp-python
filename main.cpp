#include <iostream>
#include <vector>
#include <algorithm>
#include <chrono>

int main() {
    auto t0 = std::chrono::steady_clock::now();

    std::vector<long long> nums;
    long long x;
    while (std::cin >> x) {
        nums.push_back(x);
    }

    std::sort(nums.begin(), nums.end());

    for (size_t i = 0; i < nums.size(); ++i) {
        if (i) std::cout << ' ';
        std::cout << nums[i];
    }
    std::cout << '\n';

    auto t1 = std::chrono::steady_clock::now();
    double ms = std::chrono::duration<double, std::milli>(t1 - t0).count();
    std::cerr << "C++ sort time: " << ms << " ms\n";

    return 0;
}