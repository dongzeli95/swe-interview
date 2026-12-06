"""
LeetCode 489: Robot Room Cleaner
https://leetcode.com/problems/robot-room-cleaner/

A robot is placed in an unknown cell of a room (grid of 0 = wall, 1 = empty) and
faces up. It has an API: move() (returns True and advances if the cell ahead is
empty, else False), turnLeft(), turnRight(), and clean(). Clean the entire room
using only this API.

Ex1:
Input: room = [[1,1,1,1,1,0,1,1],[1,1,1,1,1,0,1,1],[1,0,1,1,1,1,1,1],[0,0,0,1,0,0,0,0],[1,1,1,1,1,1,1,1]], row = 1, col = 3
Output: every reachable empty cell is cleaned

Approaches:
    1. DFS with backtracking: clean the current cell, try the four directions in
       clockwise order, recurse into unvisited cells and physically move back
       (turn around, move, turn around) afterwards.
       Time: O(N) cells, Space: O(N).
"""

class Solution(object):
    visited = set()
    vector = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def dfs(self, x, y, dir, robot):
        robot.clean()
        self.visited.add((x, y))
        for i in range(4):
            idx = (dir+i) % 4
            tempX = x + self.vector[idx][0]
            tempY = y + self.vector[idx][1]

            if not (tempX, tempY) in self.visited and robot.move() == True:
                self.dfs(tempX, tempY, idx, robot)
                self.move_back(robot)

            robot.turnRight()
    
    def move_back(self, robot):
        robot.turnLeft()
        robot.turnLeft()
        robot.move()
        robot.turnLeft()
        robot.turnLeft()

    def cleanRoom(self, robot):
        self.visited = set()
        self.dfs(0, 0, 0, robot)


if __name__ == "__main__":
    class Robot:
        def __init__(self, room, row, col):
            self.room = room
            self.r, self.c = row, col
            self.d = 0  # 0 up, 1 right, 2 down, 3 left
            self.cleaned = set()

        def move(self):
            dr = [-1, 0, 1, 0][self.d]
            dc = [0, 1, 0, -1][self.d]
            nr, nc = self.r + dr, self.c + dc
            if 0 <= nr < len(self.room) and 0 <= nc < len(self.room[0]) and self.room[nr][nc] == 1:
                self.r, self.c = nr, nc
                return True
            return False

        def turnLeft(self):
            self.d = (self.d - 1) % 4

        def turnRight(self):
            self.d = (self.d + 1) % 4

        def clean(self):
            self.cleaned.add((self.r, self.c))

    room = [
        [1, 1, 1, 1, 1, 0, 1, 1],
        [1, 1, 1, 1, 1, 0, 1, 1],
        [1, 0, 1, 1, 1, 1, 1, 1],
        [0, 0, 0, 1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1, 1, 1],
    ]
    robot = Robot(room, 1, 3)
    Solution().cleanRoom(robot)
    # Reachable cells from (1, 3): everything except the isolated bits (0,6),(0,7),(1,6),(1,7)
    # which are connected via row 2, so check against a BFS of the room.
    seen = {(1, 3)}
    stack = [(1, 3)]
    while stack:
        r, c = stack.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < 5 and 0 <= nc < 8 and room[nr][nc] == 1 and (nr, nc) not in seen:
                seen.add((nr, nc))
                stack.append((nr, nc))
    assert robot.cleaned == seen
    print("All tests passed.")
