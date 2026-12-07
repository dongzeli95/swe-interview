"""
LeetCode 31: Next Permutation
https://leetcode.com/problems/next-permutation/

Rearrange nums into the lexicographically next greater permutation of numbers.
If no such arrangement is possible, rearrange it as the lowest possible order
(sorted ascending). The replacement must be in place with O(1) extra memory.

Ex1:
Input: nums = [1,2,3]
Output: [1,3,2]

Ex2:
Input: nums = [3,2,1]
Output: [1,2,3]

Ex3:
Input: nums = [1,1,5]
Output: [1,5,1]

Approaches:
    1. next_permutation: Find the rightmost decreasing suffix, swap the pivot
       with the smallest element in the suffix greater than the pivot, then
       reverse the suffix. Time: O(n), Space: O(1).
"""

from typing import List


# Intuition: need to find a sequence such that it keeps decreasing to the right side.
# The index before this sequence is the position we want to swap i.
# And then we would want to sort the sequence after i. reversing it is enough.
# Time: O(n), Space: O(1)
def next_permutation(nums: List[int]) -> None:
    n = len(nums)
    i, j = n - 2, n - 1
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    # reverse nums[i+1:] in place
    left, right = i + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


if __name__ == "__main__":
    nums = [1, 2, 3]
    next_permutation(nums)
    assert nums == [1, 3, 2]

    nums = [3, 2, 1]
    next_permutation(nums)
    assert nums == [1, 2, 3]

    nums = [1, 1, 5]
    next_permutation(nums)
    assert nums == [1, 5, 1]

    nums = [1]
    next_permutation(nums)
    assert nums == [1]
    print("All tests passed.")
