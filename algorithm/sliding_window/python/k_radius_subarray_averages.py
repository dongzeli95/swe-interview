"""
LeetCode 2090: K Radius Subarray Averages
https://leetcode.com/problems/k-radius-subarray-averages/

Given a 0-indexed array `nums` of length n and an integer k, build an array
`avgs` of length n where avgs[i] is the integer-division average of the
subarray centered at i with radius k (indices i-k .. i+k inclusive). When
there are fewer than k elements on either side of i, avgs[i] = -1.

Ex1:
Input: nums = [7,4,3,9,1,8,5,2,6], k = 3
Output: [-1,-1,-1,5,4,4,-1,-1,-1]

Ex2:
Input: nums = [100000], k = 0
Output: [100000]

Approaches:
    1. Sliding window with running sum: Time: O(n), Space: O(n).
"""

from typing import List


# Time: O(n), Space: O(n)
def getAverages(nums: List[int], k: int) -> List[int]:
    if not nums:
        return []

    total = 0
    n = len(nums)
    res = [-1] * n
    for i in range(n):
        total += nums[i]
        if i >= 2 * k:
            res[i - k] = total // (2 * k + 1)
            total -= nums[i - 2 * k]

    return res


if __name__ == "__main__":
    assert getAverages([7, 4, 3, 9, 1, 8, 5, 2, 6], 3) == [-1, -1, -1, 5, 4, 4, -1, -1, -1]
    assert getAverages([100000], 0) == [100000]
    assert getAverages([8], 100000) == [-1]
    print("All tests passed.")
