"""
LeetCode 2477: Minimum Fuel Cost to Report to the Capital
https://leetcode.com/problems/minimum-fuel-cost-to-report-to-the-capital/

A tree of n cities (0..n-1, n-1 bidirectional roads) has its capital at city 0.
Each city has a car with `seats` seats and one representative who must reach the
capital; representatives may share cars. Traveling one road costs one liter of
fuel. Return the minimum liters of fuel needed to reach the capital.

Ex1:
Input: roads = [[0,1],[0,2],[0,3]], seats = 5
Output: 3

Ex2:
Input: roads = [[3,1],[3,2],[1,0],[0,4],[0,5],[4,6]], seats = 2
Output: 7

Ex3:
Input: roads = [], seats = 1
Output: 0

Approaches:
    1. DFS from capital: build adjacency list, DFS from node 0, and at each
       non-root node accumulate ceil(representatives_in_subtree / seats) fuel.
       Time: O(n), Space: O(n) for adjacency list + recursion stack.
"""

from collections import defaultdict
from math import ceil
from typing import List


class Solution:
    def __init__(self) -> None:
        self.fuel: int = 0

    def dfs(self, node: int, parent: int, adj: List[List[int]], seats: int) -> int:
        # The node itself has one representative.
        representatives = 1
        for child in adj[node]:
            if child != parent:
                # Add count of representatives in each child subtree to the parent subtree.
                representatives += self.dfs(child, node, adj, seats)

        if node != 0:
            # Count the fuel it takes to move to the parent node.
            # Root node does not have any parent so we ignore it.
            self.fuel += ceil(representatives / seats)
        return representatives

    def minimumFuelCost(self, roads: List[List[int]], seats: int) -> int:
        n = len(roads) + 1
        adj: List[List[int]] = [[] for _ in range(n)]
        for road in roads:
            adj[road[0]].append(road[1])
            adj[road[1]].append(road[0])
        self.dfs(0, -1, adj, seats)
        return self.fuel


if __name__ == "__main__":
    assert Solution().minimumFuelCost([[0, 1], [0, 2], [0, 3]], 5) == 3
    assert Solution().minimumFuelCost([[3, 1], [3, 2], [1, 0], [0, 4], [0, 5], [4, 6]], 2) == 7
    assert Solution().minimumFuelCost([], 1) == 0
    print("All tests passed.")
