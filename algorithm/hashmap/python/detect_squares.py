"""
LeetCode 2013: Detect Squares
https://leetcode.com/problems/detect-squares/

You are given a stream of points on the X-Y plane. Design an algorithm that:
adds new points from the stream into a data structure (duplicates allowed and
treated as different points), and given a query point, counts the number of
ways to choose three points from the data structure such that the three
points and the query point form an axis-aligned square with positive area.

Ex1:
Input: add([3,10]), add([11,2]), add([3,2]), count([11,10]), count([14,8]),
       add([11,2]), count([11,10])
Output: 1, 0, 2

Approaches:
    1. Hash map of point counts + points list. add: O(1). count: O(n), n is the
       number of add() calls; iterate all stored points treating each as the
       opposite diagonal corner p3, then multiply counts of the two implied
       corners p2=(x1,y3) and p4=(x3,y1). Space: O(n).
"""
from collections import defaultdict
from typing import List


class DetectSquares:
    def __init__(self):
        # cntPoints[(x, y)] -> number of times point has been added
        self.cntPoints = defaultdict(int)
        # list of all added points (duplicates preserved)
        self.points: List[tuple] = []

    def add(self, point: List[int]) -> None:
        self.cntPoints[(point[0], point[1])] += 1
        self.points.append((point[0], point[1]))

    # Time: O(n)
    def count(self, point: List[int]) -> int:
        x1, y1 = point[0], point[1]
        ans = 0
        for x3, y3 in self.points:
            # Skip empty square (same x) or invalid (not on a diagonal)
            if abs(x1 - x3) == 0 or abs(x1 - x3) != abs(y1 - y3):
                continue
            ans += self.cntPoints[(x1, y3)] * self.cntPoints[(x3, y1)]
        return ans


if __name__ == "__main__":
    ds = DetectSquares()
    ds.add([3, 10])
    ds.add([11, 2])
    ds.add([3, 2])
    assert ds.count([11, 10]) == 1
    assert ds.count([14, 8]) == 0
    ds.add([11, 2])
    assert ds.count([11, 10]) == 2
    print("All tests passed.")
