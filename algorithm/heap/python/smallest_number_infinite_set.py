"""
LeetCode 2336: Smallest Number in Infinite Set
https://leetcode.com/problems/smallest-number-in-infinite-set/

You have a set which contains all positive integers [1, 2, 3, 4, 5, ...].
Implement SmallestInfiniteSet with popSmallest(), which removes and returns
the smallest integer in the set, and addBack(num), which adds a positive
integer num back into the set if it is not already there.

Ex1:
Input: addBack(2), popSmallest(), popSmallest(), popSmallest(), addBack(1),
       popSmallest(), popSmallest(), popSmallest()
Output: (none), 1, 2, 3, (none), 1, 4, 5

Approaches:
    1. SmallestInfiniteSetAddBackWithPQ: min-heap tracks addBack candidates
       below currMin. n = #addBack, m = #popSmallest.
       Time: O((m+n)*log(n)), Space: O(n).
    2. SmallestInfiniteSet: two sorted sets, popSet (already popped) and
       backSet (added back). Time: O((m+n)*log(m+n)), Space: O(m+n).
"""
import heapq
try:
    from sortedcontainers import SortedSet
except ImportError:  # minimal bisect-based fallback so the file runs standalone
    import bisect

    class SortedSet:
        def __init__(self):
            self._a = []

        def add(self, v):
            i = bisect.bisect_left(self._a, v)
            if i == len(self._a) or self._a[i] != v:
                self._a.insert(i, v)

        def remove(self, v):
            i = bisect.bisect_left(self._a, v)
            if i == len(self._a) or self._a[i] != v:
                raise KeyError(v)
            del self._a[i]

        def __contains__(self, v):
            i = bisect.bisect_left(self._a, v)
            return i < len(self._a) and self._a[i] == v

        def __getitem__(self, i):
            return self._a[i]

        def __len__(self):
            return len(self._a)


# Priority queue on addBack operation.
# Use a min heap to keep track of potential smallest number candidates.
#
# n: number of addBack, m: number of popSmallest
# Time complexity: O((m+n)*log(n)), Space complexity: O(n)
class SmallestInfiniteSetAddBackWithPQ:
    def __init__(self) -> None:
        self.curr_min = 1
        self.pq: list[int] = []  # min-heap
        self.exist: set[int] = set()

    def popSmallest(self) -> int:
        if not self.pq:
            res = self.curr_min
            self.curr_min += 1
            return res

        res = heapq.heappop(self.pq)
        # Don't forget to remove the number from the set.
        self.exist.discard(res)
        return res

    def addBack(self, num: int) -> None:
        # If the number is already in the set, we don't need to do anything.
        # If the number is greater than the current min, meaning we haven't popped it yet.
        if num in self.exist or num >= self.curr_min:
            return

        heapq.heappush(self.pq, num)
        self.exist.add(num)


# Two sets: popSet and backSet.
#
# n: number of addBack, m: number of popSmallest
# Time complexity: O((m+n)*log(m+n)), Space complexity: O(m+n)
class SmallestInfiniteSet:
    def __init__(self) -> None:
        self.pop_set: SortedSet = SortedSet()
        self.back_set: SortedSet = SortedSet()

    def popSmallest(self) -> int:
        if not self.pop_set and not self.back_set:
            self.pop_set.add(1)
            return 1

        if not self.back_set:
            last_pop = self.pop_set[-1]
            res = last_pop + 1
            self.pop_set.add(res)
            return res
        else:
            res = self.back_set[0]
            self.back_set.remove(res)
            self.pop_set.add(res)
            return res

    def addBack(self, num: int) -> None:
        if num not in self.pop_set:
            return

        self.back_set.add(num)
        self.pop_set.remove(num)


if __name__ == "__main__":
    s = SmallestInfiniteSet()

    s.addBack(2)
    assert s.popSmallest() == 1
    assert s.popSmallest() == 2
    assert s.popSmallest() == 3
    s.addBack(1)
    assert s.popSmallest() == 1
    assert s.popSmallest() == 4
    assert s.popSmallest() == 5

    s_pq = SmallestInfiniteSetAddBackWithPQ()
    s_pq.addBack(2)
    assert s_pq.popSmallest() == 1
    assert s_pq.popSmallest() == 2
    assert s_pq.popSmallest() == 3
    s_pq.addBack(1)
    assert s_pq.popSmallest() == 1
    assert s_pq.popSmallest() == 4
    assert s_pq.popSmallest() == 5

    print("All tests passed.")
