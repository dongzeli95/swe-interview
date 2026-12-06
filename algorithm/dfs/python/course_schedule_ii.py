"""
LeetCode 210: Course Schedule II
https://leetcode.com/problems/course-schedule-ii/

There are numCourses courses labeled 0..numCourses-1. prerequisites[i] = [ai, bi]
means you must take course bi before course ai. Return an ordering of courses
that finishes all courses (any valid one), or [] if it is impossible.

Ex1:
Input: numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]

Ex2:
Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,2,1,3] (or [0,1,2,3])

Ex3:
Input: numCourses = 1, prerequisites = []
Output: [0]

Approaches:
    1. DFS topological sort: 3-state visited array (0 = unvisited, 1 = visiting,
       2 = processed); post-order reversed gives the order.
       Time: O(V + E), Space: O(V + E).
"""

from collections import defaultdict
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        visited = [0] * numCourses
        res: List[int] = []

        # Create graph: edge from prerequisite -> course
        for p in prerequisites:
            graph[p[1]].append(p[0])

        def dfs(course: int) -> bool:
            if visited[course] == 1:  # cycle detected
                return False
            if visited[course] == 2:  # already processed
                return True

            visited[course] = 1

            for next_course in graph[course]:
                if not dfs(next_course):
                    return False

            visited[course] = 2
            res.append(course)

            return True

        for i in range(numCourses):
            if not dfs(i):
                return []  # return empty array if cycle is detected

        res.reverse()
        return res


if __name__ == "__main__":
    sol = Solution()

    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    res = sol.findOrder(4, prerequisites)
    assert sorted(res) == [0, 1, 2, 3]
    pos = {c: i for i, c in enumerate(res)}
    for a, b in prerequisites:
        assert pos[b] < pos[a]

    prerequisites = [[1, 0], [0, 1]]
    res = sol.findOrder(2, prerequisites)
    expected: List[int] = []
    assert res == expected

    assert sol.findOrder(1, []) == [0]
    assert sol.findOrder(2, [[1, 0]]) == [0, 1]
    print("All tests passed.")
