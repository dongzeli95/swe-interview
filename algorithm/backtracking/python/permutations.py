"""
LeetCode 46: Permutations
https://leetcode.com/problems/permutations/

Given an array nums of distinct integers, return all the possible
permutations. You can return the answer in any order.

Ex1:
Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

Ex2:
Input: nums = [0,1]
Output: [[0,1],[1,0]]

Ex3:
Input: nums = [1]
Output: [[1]]

Approaches:
    1. Backtracking with in-place swaps. A set of length n has n! permutations
       and each needs O(n) to copy. Time: O(n*n!), Space: O(n).
"""

def dfs(idx, nums, res):
    if idx == len(nums):
        res.append(nums.copy())

    n = len(nums)
    for i in range(idx, n):
        nums[i], nums[idx] = nums[idx], nums[i]
        dfs(idx+1, nums, res)
        nums[i], nums[idx] = nums[idx], nums[i]

def permute(nums):
    res = []
    dfs(0, nums, res)
    return res


if __name__ == "__main__":
    assert sorted(permute([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3],
                                          [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert sorted(permute([0, 1])) == [[0, 1], [1, 0]]
    assert permute([1]) == [[1]]
    print("All tests passed.")
