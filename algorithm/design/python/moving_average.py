"""
LeetCode 346: Moving Average from Data Stream
https://leetcode.com/problems/moving-average-from-data-stream/

Given a stream of integers and a window size, calculate the moving average of
all integers in the sliding window.

Ex1:
Input: MovingAverage(3); next(1); next(10); next(3); next(5)
Output: 1.0, 5.5, 4.66667, 6.0

Approaches:
1. MovingAverage (deque + running sum): next() runs in O(1) time, O(size) space.
"""

from collections import deque


# Time: O(1), Space: O(size)
class MovingAverage:
    def __init__(self, size: int):
        self.s = size
        self.nums = deque()
        self.sum = 0

    def next(self, val: int) -> float:
        self.sum += val
        self.nums.append(val)
        if len(self.nums) > self.s:
            self.sum -= self.nums.popleft()

        return self.sum / len(self.nums)


if __name__ == "__main__":
    ma = MovingAverage(3)
    assert ma.next(1) == 1.0
    assert ma.next(10) == 5.5
    assert abs(ma.next(3) - 14 / 3) < 1e-9
    assert ma.next(5) == 6.0
    print("All tests passed.")
