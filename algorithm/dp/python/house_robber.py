"""
LeetCode 198: House Robber
https://leetcode.com/problems/house-robber/

You are a professional robber planning to rob houses along a street. Each house
has a certain amount of money, but adjacent houses have connected security
systems that alert the police if two adjacent houses are robbed the same night.
Given an integer array nums with the amount at each house, return the maximum
amount you can rob tonight without alerting the police.

Ex1:
Input: nums = [1,2,3,1]
Output: 4

Ex2:
Input: nums = [2,7,9,3,1]
Output: 12

Approaches:
    1. rob (top-down recursion + memoization): Time: O(n), Space: O(n).
       Without memoization time would be exponential.
    2. robWithDP (bottom-up DP table): Time: O(n), Space: O(n).
"""

from typing import List


# Stack + Memoization
# Time complexity: O(n), Space complexity: O(n)
# Without memoization, time complexity is O(n^2)
cache: dict = {}


def robHelper(nums: List[int], idx: int) -> int:
    # Base case
    if idx < 0:
        return 0
    if idx == 0:
        return nums[0]

    if idx in cache:
        return cache[idx]

    res = max(
        robHelper(nums, idx - 1),
        robHelper(nums, idx - 2) + nums[idx],
    )
    cache[idx] = res
    return res


def rob(nums: List[int]) -> int:
    if not nums:
        return 0

    n = len(nums)
    return robHelper(nums, n - 1)


# DP
# Time complexity: O(n), Space complexity: O(n)
def robWithDP(nums: List[int]) -> int:
    if not nums:
        return 0

    n = len(nums)
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        if i == 1:
            dp[i] = nums[i - 1]
        else:
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])

    return dp[n]


if __name__ == "__main__":
    nums = [2, 7, 9, 3, 1]
    assert rob(nums) == 12
    assert robWithDP(nums) == 12

    cache.clear()
    nums = [1, 2, 3, 1]
    assert rob(nums) == 4
    assert robWithDP(nums) == 4
    print("All tests passed.")
