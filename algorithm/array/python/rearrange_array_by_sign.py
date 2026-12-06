"""
LeetCode 2149: Rearrange Array Elements by Sign
https://leetcode.com/problems/rearrange-array-elements-by-sign/

Given a 0-indexed integer array nums of even length consisting of an equal
number of positive and negative integers, rearrange the elements so that every
consecutive pair has opposite signs, the order of same-sign elements is
preserved, and the array begins with a positive integer.

Ex1:
Input: nums = [3,1,-2,-5,2,-4]
Output: [3,-2,1,-5,2,-4]

Ex2:
Input: nums = [-1,1]
Output: [1,-1]

Approaches:
    1. rearrangeArray: Split into positives and negatives, then interleave.
       Time: O(n), Space: O(n).
"""

from typing import List


# Time: O(n), Space: O(n)
def rearrangeArray(nums: List[int]) -> List[int]:
    if not nums:
        return []

    pos: List[int] = []
    negs: List[int] = []
    res: List[int] = []

    n = len(nums)
    for i in range(n):
        if nums[i] > 0:
            pos.append(nums[i])
        else:
            negs.append(nums[i])

    i1, i2 = 0, 0
    for i in range(n):
        if i % 2 == 0:
            res.append(pos[i1])
            i1 += 1
        else:
            res.append(negs[i2])
            i2 += 1

    return res


if __name__ == "__main__":
    assert rearrangeArray([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]
    assert rearrangeArray([-1, 1]) == [1, -1]
    print("All tests passed.")
