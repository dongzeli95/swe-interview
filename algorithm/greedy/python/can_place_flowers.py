"""
LeetCode 605: Can Place Flowers
https://leetcode.com/problems/can-place-flowers/

You have a long flowerbed in which some plots are planted (1) and some are not
(0). Flowers cannot be planted in adjacent plots. Given an integer array
flowerbed and an integer n, return true if n new flowers can be planted
without violating the no-adjacent-flowers rule, false otherwise.

Ex1:
Input: flowerbed = [1,0,0,0,1], n = 1
Output: true

Ex2:
Input: flowerbed = [1,0,0,0,1], n = 2
Output: false

Approaches:
    1. canPlaceFlower: Greedy single-pass scan planting whenever both neighbors
       are empty. Time: O(n), Space: O(1).
"""

from typing import List


# Time: O(n), Space: O(1)
def canPlaceFlower(flowerbed: List[int], n: int) -> bool:
    if not flowerbed:
        return n == 0

    capacity = 0
    s = len(flowerbed)
    for i in range(s):
        if flowerbed[i] == 0:
            if (i - 1 < 0 or flowerbed[i - 1] == 0) and \
               (i + 1 >= s or flowerbed[i + 1] == 0):
                capacity += 1
                flowerbed[i] = 1

    return capacity >= n


if __name__ == "__main__":
    assert canPlaceFlower([1, 0, 0, 0, 1], 1) is True
    assert canPlaceFlower([1, 0, 0, 0, 1], 2) is False
    assert canPlaceFlower([0, 0], 1) is True
    assert canPlaceFlower([0, 0, 1, 0, 1], 1) is True
    assert canPlaceFlower([0, 0, 0, 0, 0], 3) is True
    assert canPlaceFlower([1, 0, 0, 0, 0], 3) is False
    assert canPlaceFlower([1, 0, 0, 0, 0, 1], 2) is False
    print("All tests passed.")
