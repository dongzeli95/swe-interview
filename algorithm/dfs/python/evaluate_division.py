"""
LeetCode 399: Evaluate Division
https://leetcode.com/problems/evaluate-division/

Given equations Ai / Bi = values[i], answer queries Cj / Dj = ?. Return -1.0 when
an answer cannot be determined or a variable is undefined.

Ex1:
Input: equations = [["a","b"],["b","c"]], values = [2.0,3.0],
       queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
Output: [6.0,0.5,-1.0,1.0,-1.0]

Ex2:
Input: equations = [["a","b"],["b","c"],["bc","cd"]], values = [1.5,2.5,5.0],
       queries = [["a","c"],["c","b"],["bc","cd"],["cd","bc"]]
Output: [3.75,0.4,5.0,0.2]

Approaches:
    1. DFS on a weighted graph: build a bidirectional graph where edge (A -> B)
       carries weight A/B and edge (B -> A) carries 1/(A/B). For each query, DFS
       from the source until the destination is reached, multiplying edge weights
       along the way; a per-query visited set avoids cycles.
       Time: O(M * N) (M queries, N equations), Space: O(N).
"""

from collections import defaultdict
from typing import Dict, List, Tuple


class Solution:
    # graph
    # a -> b, b -> a bidirectional edge
    # a -(b, 2), b -> (a, 1/2)
    def __init__(self):
        self.graph: Dict[str, List[Tuple[str, float]]] = defaultdict(list)

    def build_graph(self, equations: List[List[str]], values: List[float]):
        for i, e in enumerate(equations):
            x = e[0]
            y = e[1]
            value = values[i]
            self.graph[x].append([y, value])
            self.graph[y].append([x, 1.0 / value])

    def dfs(
        self,
        graph: Dict[str, List[Tuple[str, float]]],
        curr: str,
        dest: str,
        visited: Dict[str, bool],
    ) -> float:
        # base case
        if curr == dest:
            return 1.0

        visited[curr] = True
        for i in graph[curr]:
            neighbor = i[0]
            v = i[1]
            if visited.get(neighbor) is not None and visited[neighbor]:
                continue
            cal = self.dfs(graph, neighbor, dest, visited)
            if cal != -1:
                return cal * v
        return -1.0

    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]],
    ) -> List[float]:
        # build the graph
        self.build_graph(equations, values)
        res: List[float] = []
        for i in queries:
            visited: Dict[str, bool] = {}
            if self.graph.get(i[0]) is None or self.graph.get(i[1]) is None:
                res.append(-1)
                continue
            v = self.dfs(self.graph, i[0], i[1], visited)
            res.append(v)
        return res


if __name__ == "__main__":
    equations1 = [["a", "b"], ["b", "c"]]
    values1 = [2.0, 3.0]
    queries1 = [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]
    expected1 = [6.00000, 0.50000, -1.00000, 1.00000, -1.00000]
    assert Solution().calcEquation(equations1, values1, queries1) == expected1

    equations2 = [["a", "b"], ["b", "c"], ["bc", "cd"]]
    values2 = [1.5, 2.5, 5.0]
    queries2 = [["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]]
    expected2 = [3.75000, 0.40000, 5.00000, 0.20000]
    assert Solution().calcEquation(equations2, values2, queries2) == expected2

    equations3 = [["a", "b"]]
    values3 = [0.5]
    queries3 = [["a", "b"], ["b", "a"], ["a", "c"], ["x", "y"]]
    expected3 = [0.50000, 2.00000, -1.00000, -1.00000]
    assert Solution().calcEquation(equations3, values3, queries3) == expected3

    equations4 = [["x1", "x2"]]
    values4 = [3.0]
    queries4 = [["x9", "x2"], ["x9", "x9"]]
    expected4 = [-1.0, -1.0]
    assert Solution().calcEquation(equations4, values4, queries4) == expected4

    print("All tests passed.")
