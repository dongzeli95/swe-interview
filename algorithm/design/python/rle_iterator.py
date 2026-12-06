"""
LeetCode 900: RLE Iterator
https://leetcode.com/problems/rle-iterator/

Design an iterator that iterates through a run-length encoded sequence.
encoding[i] is the number of times encoding[i + 1] repeats. next(n) exhausts
the next n elements and returns the last one exhausted, or -1 if fewer remain.

Ex1:
Input: RLEIterator([3,8,0,9,2,5]); next(2); next(1); next(1); next(2)
Output: 8, 8, 5, -1

Approaches:
    1. RLEIterator - In-place decrement on the current run.
       next(n): O(k) amortized over all calls where k = pairs consumed
       (each pair is visited at most once across the lifetime of the iterator).
       Space: O(1) extra (stores the encoding by reference/copy).
"""

from typing import List


class RLEIterator:
    def __init__(self, encoding: List[int]):
        self.encoding = encoding
        self.idx = 0

    def next(self, n: int) -> int:
        while n > 0 and self.idx < len(self.encoding):
            if n > self.encoding[self.idx]:
                n -= self.encoding[self.idx]
                self.idx += 2
            else:
                self.encoding[self.idx] -= n
                break

        if self.idx + 1 >= len(self.encoding):
            return -1

        return self.encoding[self.idx + 1]


if __name__ == "__main__":
    it = RLEIterator([3, 8, 0, 9, 2, 5])
    assert it.next(2) == 8
    assert it.next(1) == 8
    assert it.next(1) == 5
    assert it.next(2) == -1
    print("All tests passed.")
