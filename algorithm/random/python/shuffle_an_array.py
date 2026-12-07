"""
Shuffle an Array
https://leetcode.com/problems/shuffle-an-array/

Given an integer array nums, design an algorithm to randomly shuffle the array.
All permutations of the array should be equally likely as a result of the shuffling.
Implement shuffle() (returns a random shuffling) and reset() (returns the
original array).

Ex1:
Input: nums = [1,2,3]; shuffle(), reset(), shuffle()
Output: [3,1,2], [1,2,3], [1,3,2] (shuffles are any permutation)

Approaches:
1. Shuffle (Fisher-Yates): O(n) time, O(n) space for storing the original array.
"""

import random
from typing import List


# Time: O(n), Space: O(n)
# Fisher-Yates algorithm
class Shuffle:
    def __init__(self, nums: List[int]):
        self.nums = nums

    def shuffle(self) -> List[int]:
        shuffled = list(self.nums)
        n = len(shuffled)
        for i in range(n):
            idx = i + random.randint(0, n - i - 1)
            shuffled[i], shuffled[idx] = shuffled[idx], shuffled[i]
        return shuffled

    def reset(self) -> List[int]:
        return self.nums


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    sh = Shuffle(nums)
    for _ in range(100):
        assert sorted(sh.shuffle()) == [1, 2, 3, 4, 5]
    assert sh.reset() == [1, 2, 3, 4, 5]
    print("All tests passed.")
