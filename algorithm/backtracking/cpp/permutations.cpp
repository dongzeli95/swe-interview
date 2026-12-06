// https://leetcode.com/problems/permutations/

// Given an array nums of distinct integers, return all the possible permutations.You can return the answer in any order.
// Example 1:
// Input: nums = [1, 2, 3]
// Output : [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]

// Example 2 :
// Input : nums = [0, 1]
// Output : [[0, 1], [1, 0]]

// Example 3 :
// Input : nums = [1]
// Output : [[1]]

// Time: O(n*n!), Space: O(n)
// Giving a set of length n, the number of permutations is n!
// for each permutation, we need O(n) to copy nums

#include <vector>
#include <iostream>
#include <cassert>

using namespace std;

// Time: O(n*n!), Space: O(n)
void dfs(int idx, vector<int>& nums, vector<vector<int>>& res) {
    int n = nums.size();
    if (idx == n) {
        res.push_back(nums);
    }

    for (int i = idx; i < n; i++) {
        swap(nums[i], nums[idx]);
        dfs(idx + 1, nums, res);
        swap(nums[i], nums[idx]);
    }
}

vector<vector<int>> permute(vector<int> nums) {
    vector<vector<int>> res;
    dfs(0, nums, res);
    return res;
}

int main() {
    assert(permute({1, 2, 3}).size() == 6);
    assert((permute({0, 1}) == vector<vector<int>>{{0, 1}, {1, 0}}));
    assert((permute({1}) == vector<vector<int>>{{1}}));

    cout << "All tests passed!" << endl;
    return 0;
}
