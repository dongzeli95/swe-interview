"""
LeetCode 2251: Number of Flowers in Full Bloom
https://leetcode.com/problems/number-of-flowers-in-full-bloom/

You are given flowers where flowers[i] = [start_i, end_i] means the i-th
flower is in full bloom from start_i to end_i (inclusive), and an array
people where people[i] is the time the i-th person arrives. Return an array
answer where answer[i] is the number of flowers in full bloom when the i-th
person arrives.

Ex1:
Input: flowers = [[1,6],[3,7],[9,12],[4,13]], people = [2,3,7,11]
Output: [1,2,2,2]

Ex2:
Input: flowers = [[1,10],[3,3]], people = [3,3,2]
Output: [2,2,1]

Approaches:
    1. fullBloomFlowers: sort flowers by start, sort people, sweep people in
       order while pushing flower end times into a min-heap and popping those
       that ended before the current person. Cache count per unique person
       time, then map back to original order.
       Time: O(n log n + m * (log n + log m)), Space: O(n + m).
"""
import heapq
from typing import List


# Time: O(nlogn + m*(logn+logm)), Space: O(n+m)
def fullBloomFlowers(flowers: List[List[int]], people: List[int]) -> List[int]:
    sortedPeople = sorted(people)

    flowers.sort()
    dic = {}
    heap: List[int] = []

    i = 0
    for person in sortedPeople:
        while i < len(flowers) and flowers[i][0] <= person:
            heapq.heappush(heap, flowers[i][1])
            i += 1

        while heap and heap[0] < person:
            heapq.heappop(heap)

        dic[person] = len(heap)

    ans = [dic[person] for person in people]
    return ans


if __name__ == "__main__":
    assert fullBloomFlowers([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]) == [1, 2, 2, 2]
    assert fullBloomFlowers([[1, 10], [3, 3]], [3, 3, 2]) == [2, 2, 1]
    print("All tests passed.")
