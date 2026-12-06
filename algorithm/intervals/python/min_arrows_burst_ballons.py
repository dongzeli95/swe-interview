"""
LeetCode 452: Minimum Number of Arrows to Burst Balloons
https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Balloons are spread on the XY-plane; points[i] = [xstart, xend] is a balloon
whose horizontal diameter stretches between xstart and xend. An arrow shot
vertically from x bursts every balloon with xstart <= x <= xend. Return the
minimum number of arrows that must be shot to burst all balloons.

Ex1:
Input: points = [[10,16],[2,8],[1,6],[7,12]]
Output: 2

Ex2:
Input: points = [[1,2],[3,4],[5,6],[7,8]]
Output: 4

Ex3:
Input: points = [[1,2],[2,3],[3,4],[4,5]]
Output: 2

Approaches:
    1. findMinArrowShots: sort by start (tie-break by end), sweep and keep the
       running intersection of overlapping intervals.
       Time: O(n log n), Space: O(1).
"""
from typing import List


# Time: O(nlogn), Space: O(1)
def findMinArrowShots(points: List[List[int]]) -> int:
    if not points:
        return 0

    # O(nlogn) — sort by start, tie-break by end.
    points.sort(key=lambda p: (p[0], p[1]))

    res = 1
    n = len(points)

    curr = list(points[0])
    for i in range(1, n):
        # take intersections of two-overlapping intervals.
        if points[i][0] <= curr[1]:
            curr[0] = max(points[i][0], curr[0])
            curr[1] = min(points[i][1], curr[1])
            continue

        curr = list(points[i])
        res += 1

    return res


if __name__ == "__main__":
    assert findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    print("All tests passed.")
