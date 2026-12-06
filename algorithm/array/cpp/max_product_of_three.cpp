// https://leetcode.com/problems/maximum-product-of-three-numbers/

// Given an integer array nums, find three numbers whose product is maximum and return the maximum product.
// Example 1:
// Input: nums = [1,2,3]
// Output: 6

// Example 2:
// Input: nums = [1,2,3,4]
// Output: 24

// Example 3:
// Input: nums = [-1,-2,-3]
// Output: -6

// [1, -2, -3, -2] -> 6

// [-3, -2, -2, 1]

// Time: O(nlogn)

#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>

using namespace std;

// Time: O(nlogn)
int maximumProduct(vector<int> nums) {
    sort(nums.begin(), nums.end());
    int n = nums.size();
    return max(nums[0] * nums[1] * nums[n-1], nums[n-1] * nums[n-2] * nums[n-3]);
}

// Time: O(n), Space: O(1)
int maximumProduct2(vector<int>& nums) {
    if (nums.empty()) {
        return 0;
    }

    int mn = *min_element(nums.begin(), nums.end());
    int mx = *max_element(nums.begin(), nums.end());
    int min1 = mx, min2 = mx;
    int max1 = mn, max2 = mn, max3 = mn;

    for (int val : nums) {
        if (val < min1) {
            min2 = min1;
            min1 = val;
        } else if (val < min2) {
            min2 = val;
        }

        if (val > max1) {
            max3 = max2;
            max2 = max1;
            max1 = val;
        } else if (val > max2) {
            max3 = max2;
            max2 = val;
        } else if (val > max3) {
            max3 = val;
        }
    }

    return max(min1 * min2 * max1, max1 * max2 * max3);
}

int main() {
    vector<vector<int>> cases = {{1, 2, 3}, {1, 2, 3, 4}, {-1, -2, -3}, {1, -2, -3, -2}};
    vector<int> expected = {6, 24, -6, 6};
    for (size_t i = 0; i < cases.size(); i++) {
        assert(maximumProduct(cases[i]) == expected[i]);
        assert(maximumProduct2(cases[i]) == expected[i]);
    }

    cout << "All tests passed!" << endl;
    return 0;
}
