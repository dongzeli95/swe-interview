"""
LeetCode 286: Walls and Gates
https://leetcode.com/problems/walls-and-gates/

You are given an m x n grid `rooms` with values:
    -1  : wall/obstacle
     0  : gate
    INF : empty room (2**31 - 1)

Fill each empty room with the distance to its nearest gate. If a room cannot
reach any gate, leave it as INF.

Ex1:
Input: rooms = [[INF,-1,0,INF],[INF,INF,INF,-1],[INF,-1,INF,-1],[0,-1,INF,INF]]
Output: [[3,-1,0,1],[2,2,1,-1],[1,-1,2,-1],[0,-1,3,4]]

Ex2:
Input: rooms = [[-1]]
Output: [[-1]]

Approaches:
    1. DFS from every gate. For each gate cell, run a DFS that walks into
       neighbors only when the neighbor's stored value is strictly greater
       than the new distance we would write. This naturally prunes revisits.
       Time: O(m * n) amortized, Space: O(m * n) recursion in the worst case.
"""

from typing import List


# Time: O(m*n), Space: O(m*n)
def wallsAndGates(rooms: List[List[int]]) -> None:
    for i in range(len(rooms)):
        for j in range(len(rooms[i])):
            if rooms[i][j] == 0:
                dfs(rooms, i, j, 0)


def dfs(rooms: List[List[int]], i: int, j: int, val: int) -> None:
    if (
        i < 0
        or i >= len(rooms)
        or j < 0
        or j >= len(rooms[i])
        or rooms[i][j] < val
    ):
        return
    rooms[i][j] = val
    dfs(rooms, i + 1, j, val + 1)
    dfs(rooms, i - 1, j, val + 1)
    dfs(rooms, i, j + 1, val + 1)
    dfs(rooms, i, j - 1, val + 1)


if __name__ == "__main__":
    INF = 2147483647
    rooms = [[INF, -1, 0, INF], [INF, INF, INF, -1], [INF, -1, INF, -1], [0, -1, INF, INF]]
    wallsAndGates(rooms)
    assert rooms == [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]]

    rooms = [[-1]]
    wallsAndGates(rooms)
    assert rooms == [[-1]]
    print("All tests passed.")
