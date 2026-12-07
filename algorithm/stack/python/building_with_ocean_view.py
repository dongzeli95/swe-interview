"""
LeetCode 1730: Buildings With an Ocean View
https://leetcode.com/problems/buildings-with-an-ocean-view/

There are n buildings in a line. The ocean is to the right of the buildings.
A building has an ocean view if all the buildings to its right have a strictly
smaller height. Return the indices (sorted ascending) of buildings with an
ocean view.

Ex1:
Input: heights = [4,2,3,1]
Output: [0,2,3]

Ex2:
Input: heights = [4,3,2,1]
Output: [0,1,2,3]

Ex3:
Input: heights = [1,3,2,4]
Output: [3]

Approaches:
    1. findBuildings (monotonic stack, left-to-right): maintain a
       monotonic-decreasing stack of indices; pop while the current building is
       >= the top, then push the current index. Time: O(n), Space: O(n).
"""

from typing import List


def findBuildings(heights: List[int]) -> List[int]:
    if not heights:
        return []

    res: List[int] = []
    n = len(heights)
    for i in range(n):
        while res and heights[i] >= heights[res[-1]]:
            res.pop()

        res.append(i)

    return res


if __name__ == "__main__":
    assert findBuildings([4, 2, 3, 1]) == [0, 2, 3]
    assert findBuildings([4, 3, 2, 1]) == [0, 1, 2, 3]
    assert findBuildings([1, 3, 2, 4]) == [3]
    print("All tests passed.")
