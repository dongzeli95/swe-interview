"""
LeetCode 295: Find Median from Data Stream
https://leetcode.com/problems/find-median-from-data-stream/

The median is the middle value in an ordered integer list; if the size is
even, it is the mean of the two middle values. Implement MedianFinder with
addNum(num), which adds an integer from the data stream, and findMedian(),
which returns the median of all elements so far.

Ex1:
Input: addNum(1), addNum(2), findMedian(), addNum(3), findMedian()
Output: 1.5, 2.0

Approaches:
    1. Two heaps (max-heap `lo` for lower half, min-heap `hi` for upper half).
       addNum: O(log n), findMedian: O(1), Space: O(n).
"""
import heapq


class MedianFinder:
    def __init__(self) -> None:
        # `lo` is a max-heap of the lower half (negated values because
        # Python's heapq is a min-heap).
        self.lo: list[int] = []
        # `hi` is a min-heap of the upper half.
        self.hi: list[int] = []

    # Adds a number into the data structure.
    def addNum(self, num: int) -> None:
        # Add to max heap.
        heapq.heappush(self.lo, -num)

        # Balancing step: move the max of `lo` into `hi`.
        heapq.heappush(self.hi, -heapq.heappop(self.lo))

        # Rebalance: `lo` should have equal or one more element than `hi`.
        if len(self.lo) < len(self.hi):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    # Returns the median of current data stream.
    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) * 0.5


if __name__ == "__main__":
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0
    print("All tests passed.")
