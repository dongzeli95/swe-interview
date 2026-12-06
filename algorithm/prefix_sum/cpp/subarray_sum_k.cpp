// https://leetcode.com/problems/subarray-sums-divisible-by-k/

// Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.
// A subarray is a contiguous part of an array.

// Ex1:
// Input: nums = [4,5,0,-2,-3,1], k = 5
// Output: 7
// Explanation: There are 7 subarrays with a sum divisible by k = 5:
// [4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]

// Ex2:
// Input: nums = [5], k = 9
// Output: 0

// [0, 4, 9, 9, 7, 4, 5]
// hash map keep track of sums count.
// Time: O(n), Space: O(k)

#include <vector>
#include <unordered_map>
#include <iostream>
#include <cassert>

using namespace std;

// Hash map keeps track of prefix-sum remainder counts.
// Time: O(n), Space: O(k)
int subarrayDivByK(vector<int>& nums, int k) {
    unordered_map<int, int> modMaps;
    modMaps[0] = 1;
    int sum = 0;
    int res = 0;
    for (int v : nums) {
        sum += v;
        int m = ((sum % k) + k) % k;  // python-style non-negative modulo
        res += modMaps[m];
        modMaps[m]++;
    }
    return res;
}

int main() {
    vector<int> nums = {4, 5, 0, -2, -3, 1};
    assert(subarrayDivByK(nums, 5) == 7);

    nums = {5};
    assert(subarrayDivByK(nums, 9) == 0);

    cout << "All tests passed!" << endl;
    return 0;
}
