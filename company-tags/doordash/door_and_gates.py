"""
DoorDash: Nearest DashMart (classic "walls and gates" style grid BFS)

Given a grid where 'X' is blocked, 'D' is a DashMart and ' ' is open floor,
and a list of locations, return for every location the shortest walking
distance to the nearest DashMart (-1 if unreachable).

    grid = [[' ', 'X', 'D'],
            [' ', ' ', 'D'],
            [' ', 'X', ' ']]
    locations = [(0, 0), (1, 0)]  ->  [3, 2]

Follow up: the grid also contains 'C' (customers). Every customer goes to the
nearest DashMart; return the DashMart that receives the most customers.

    grid = [[' ', 'X', 'D'],
            ['C', ' ', 'D'],
            [' ', 'C', ' ']]       ->  (1, 2)

Approaches:
1. Multi-source BFS: start from every 'D' at distance 0 and expand level by
   level, so each cell is first reached by its nearest DashMart. For the
   follow up, each BFS entry also carries the origin DashMart it came from.
   Time: O(m * n), Space: O(m * n).
"""
from collections import Counter, deque

DIRS = ((0, -1), (-1, 0), (0, 1), (1, 0))


def get_distances(grid, locations):
    """Distance from each location to its nearest 'D' (-1 if unreachable)."""
    m, n = len(grid), len(grid[0])
    dist = [[-1] * n for _ in range(m)]
    q = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "D":
                dist[i][j] = 0
                q.append((i, j))

    while q:
        x, y = q.popleft()
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < m and 0 <= ny < n):
                continue
            if grid[nx][ny] == "X" or dist[nx][ny] != -1:
                continue
            dist[nx][ny] = dist[x][y] + 1
            q.append((nx, ny))

    return [dist[x][y] for x, y in locations]


def get_dash_with_most_customers(grid):
    """Return the (row, col) of the 'D' serving the most 'C' customers."""
    m, n = len(grid), len(grid[0])
    dist = [[-1] * n for _ in range(m)]
    origin = [[(-1, -1)] * n for _ in range(m)]
    q = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "D":
                dist[i][j] = 0
                origin[i][j] = (i, j)
                q.append((i, j))

    while q:
        x, y = q.popleft()
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < m and 0 <= ny < n):
                continue
            if grid[nx][ny] == "X" or dist[nx][ny] != -1:
                continue
            dist[nx][ny] = dist[x][y] + 1
            origin[nx][ny] = origin[x][y]
            q.append((nx, ny))

    customers = Counter()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "C" and origin[i][j] != (-1, -1):
                customers[origin[i][j]] += 1

    best, candidate = 0, (-1, -1)
    for dash, cnt in customers.items():
        if cnt > best:
            best, candidate = cnt, dash
    return candidate


if __name__ == "__main__":
    grid = [[" ", "X", "D"], [" ", " ", "D"], [" ", "X", " "]]
    assert get_distances(grid, [(0, 0), (1, 0)]) == [3, 2]

    grid = [[" ", "X", "D"], [" ", " ", "D"], ["D", "X", " "]]
    assert get_distances(grid, [(0, 0), (1, 0)]) == [2, 1]

    grid = [["D", "D"], ["D", "D"]]
    assert get_distances(grid, [(0, 0), (0, 1)]) == [0, 0]

    grid = [["X", "D"], ["X", " "]]
    assert get_distances(grid, [(0, 0), (1, 1)]) == [-1, 1]

    grid = [[" ", "X", "D"], ["C", " ", "D"], [" ", "C", " "]]
    assert get_dash_with_most_customers(grid) == (1, 2)

    print("All tests passed.")
