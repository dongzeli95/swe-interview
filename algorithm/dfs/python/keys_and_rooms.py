"""
LeetCode 841: Keys and Rooms
https://leetcode.com/problems/keys-and-rooms/

There are n rooms labeled 0..n-1 and all rooms are locked except room 0. Visiting
a room gives you a set of keys (rooms[i]), each unlocking the room with that
number. Return true if you can visit all the rooms, or false otherwise.

Ex1:
Input: rooms = [[1],[2],[3],[]]
Output: true

Ex2:
Input: rooms = [[1,3],[3,0,1],[2],[0]]
Output: false

Approaches:
    1. DFS with a visited set. N = number of rooms, E = number of keys.
       Time: O(N + E), Space: O(N).
"""

from typing import List, Set


# N is number of rooms, E is number of keys
# Time: O(N+E), Space: O(N)
def dfs(curr: int, rooms: List[List[int]], visited: Set[int]) -> None:
    for nxt in rooms[curr]:
        if nxt in visited:
            continue
        visited.add(nxt)
        dfs(nxt, rooms, visited)


def canVisitAllRooms(rooms: List[List[int]]) -> bool:
    n = len(rooms)
    visited: Set[int] = set()
    visited.add(0)
    dfs(0, rooms, visited)

    return len(visited) == n


if __name__ == "__main__":
    rooms1 = [[1], [2], [3], []]
    assert canVisitAllRooms(rooms1) is True

    rooms2 = [[1, 3], [3, 0, 1], [2], [0]]
    assert canVisitAllRooms(rooms2) is False
    print("All tests passed.")
