"""
LeetCode 480: Sliding Window Median
https://leetcode.com/problems/sliding-window-median/

Maintain the running median of the last `cap` values inserted (the median is
the middle value of the window, or the mean of the two middle values when the
window size is even).

Ex1:
Input: cap = 2, add 1, 2, 3, 1, 9
Output (median after each add): 1, 1.5, 2.5, 2, 5

Approaches:
    1. Median class using a sorted multiset with an index tracking the
       lower-median position, plus a deque for FIFO eviction.
       add_value: O(log n), get_median: O(1) (indexed access).

Python note: the C++ solution uses std::multiset<int> and an iterator at the
(lower) median. Python's stdlib has no sorted multiset, so we use
sortedcontainers.SortedList (with a tiny bisect-based fallback if it is not
installed). The median position is an integer index `it`, mirroring the C++
iterator arithmetic 1-to-1.
"""
from collections import deque
try:
    from sortedcontainers import SortedList
except ImportError:  # minimal bisect-based fallback so the file runs standalone
    import bisect

    class SortedList:
        def __init__(self):
            self._a = []

        def add(self, v):
            bisect.insort(self._a, v)

        def remove(self, v):
            i = bisect.bisect_left(self._a, v)
            if i == len(self._a) or self._a[i] != v:
                raise ValueError(v)
            del self._a[i]

        def __getitem__(self, i):
            return self._a[i]

        def __len__(self):
            return len(self._a)

        def __iter__(self):
            return iter(self._a)


class Median:
    def __init__(self, cap: int):
        self.ms = SortedList()
        self.dq: deque[int] = deque()
        self.cap = cap
        self.it = 0  # index into self.ms pointing at the (lower) median
        self.curr_pos = 0

    # O(log n)
    def add_value(self, val: int) -> None:
        # Insert the new value
        self.ms.add(val)
        self.dq.append(val)

        # Adjust the iterator for the first element
        if len(self.ms) == 1:
            self.it = 0
            return

        # Adjust the iterator if the new element is less than the current median
        if val < self.ms[self.it]:
            self.it -= 1

        # If the size exceeds the capacity, remove the oldest element
        if len(self.dq) > self.cap:
            front = self.dq.popleft()
            if front <= self.ms[self.it]:
                self.it += 1
            self.ms.remove(front)
            # Re-anchor on the lower median after eviction (the incremental
            # adjustment above can drift out of range).
            self.it = (len(self.ms) - 1) // 2

    # Time: O(1) amortized (indexed access is O(log n) in SortedList)
    def get_median(self) -> float:
        is_odd = len(self.ms) % 2
        if is_odd:
            return float(self.ms[self.it])
        else:
            return (self.ms[self.it] + self.ms[self.it + 1]) / 2.0

    def debug(self) -> None:
        for i in self.ms:
            print(i)




if __name__ == "__main__":
    median = Median(2)
    median.add_value(1)
    assert median.get_median() == 1
    median.add_value(2)
    assert median.get_median() == 1.5
    median.add_value(3)
    assert median.get_median() == 2.5
    median.add_value(1)
    assert median.get_median() == 2
    median.add_value(9)
    assert median.get_median() == 5
    print("All tests passed.")
