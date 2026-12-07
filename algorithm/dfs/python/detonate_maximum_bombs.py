"""
LeetCode 2101: Detonate the Maximum Bombs
https://leetcode.com/problems/detonate-the-maximum-bombs/

Given bombs[i] = [xi, yi, ri] (location and circular range radius), detonating a
bomb triggers all bombs within its range, which cascade further. Return the
maximum number of bombs that can be detonated by detonating a single bomb.

Ex1:
Input: bombs = [[2,1,3],[6,1,4]]
Output: 2

Ex2:
Input: bombs = [[1,1,5],[10,10,5]]
Output: 1

Ex3:
Input: bombs = [[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]
Output: 5

Approaches:
    1. DFS from each bomb over an implicit adjacency (recompute distances on the fly).
       Time: O(n^3) -- n starting bombs, each DFS traverses up to n^2 edges.
       Space: O(n) for the visited set and recursion stack
       (O(n^2) if an explicit adjacency graph were precomputed).
"""

from typing import List, Set


# Cannot use naive approach for x+r, x-r, y+r, y-r because that's a rectangular
# coverage, we want circular.
def distanceSquare(x1: int, x2: int, y1: int, y2: int) -> int:
    return (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)


# Time: O(n^3), we are trying for n bombs and each graph have worst of n^2 edges.
# Space: O(n), but if we build our own graph for saving avg time complexity,
# space would be O(n^2)
def dfs(bombs: List[List[int]],
        idx: int,
        x: int, y: int, r: int,
        detonated: Set[int]) -> None:
    n = len(bombs)
    for i in range(n):
        nx = bombs[i][0]
        ny = bombs[i][1]
        nr = bombs[i][2]
        if r * r < distanceSquare(x, nx, y, ny):
            continue
        if i in detonated:
            continue
        detonated.add(i)

        dfs(bombs, i, nx, ny, nr, detonated)


def maximumDetonation(bombs: List[List[int]]) -> int:
    n = len(bombs)
    res = 0
    for i in range(n):
        detonated: Set[int] = set()
        detonated.add(i)
        dfs(bombs, i, bombs[i][0], bombs[i][1], bombs[i][2], detonated)
        count = len(detonated)
        res = max(res, count)

    return res


if __name__ == "__main__":
    assert maximumDetonation([[2, 1, 3], [6, 1, 4]]) == 2
    assert maximumDetonation([[1, 1, 5], [10, 10, 5]]) == 1
    assert maximumDetonation([[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]) == 5
    print("All tests passed.")
