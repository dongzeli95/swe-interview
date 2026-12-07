// https://leetcode.com/problems/robot-room-cleaner/

// Given a robot cleaner in a room modeled as a grid, clean the entire room using the
// provided Robot API (move, turnLeft, turnRight, clean). The robot starts at an unknown
// cell facing up. Each grid cell is either empty (1) or a wall (0).

#include <vector>
#include <set>
#include <utility>
#include <iostream>
#include <cassert>

using namespace std;

// Mock robot for local testing. Facing: 0 = up, 1 = right, 2 = down, 3 = left.
class Robot {
public:
    Robot(vector<vector<int>> room, int r, int c) : room(room), r(r), c(c), dir(0) {}

    bool move() {
        int nr = r + dr[dir], nc = c + dc[dir];
        if (nr < 0 || nc < 0 || nr >= (int)room.size() || nc >= (int)room[0].size() || room[nr][nc] == 0) {
            return false;
        }
        r = nr;
        c = nc;
        return true;
    }
    void turnLeft() { dir = (dir + 3) % 4; }
    void turnRight() { dir = (dir + 1) % 4; }
    void clean() { cleaned.insert({r, c}); }

    vector<vector<int>> room;
    int r, c, dir;
    set<pair<int, int>> cleaned;

private:
    const int dr[4] = {-1, 0, 1, 0};
    const int dc[4] = {0, 1, 0, -1};
};

class Solution {
public:
    void cleanRoom(Robot& robot) {
        visited.clear();
        dfs(0, 0, 0, robot);
    }

private:
    set<pair<int, int>> visited;
    const int vec[4][2] = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}};

    void dfs(int x, int y, int dir, Robot& robot) {
        robot.clean();
        visited.insert({x, y});
        for (int i = 0; i < 4; i++) {
            int idx = (dir + i) % 4;
            int tx = x + vec[idx][0];
            int ty = y + vec[idx][1];

            if (!visited.count({tx, ty}) && robot.move()) {
                dfs(tx, ty, idx, robot);
                moveBack(robot);
            }
            robot.turnRight();
        }
    }

    void moveBack(Robot& robot) {
        robot.turnLeft();
        robot.turnLeft();
        robot.move();
        robot.turnLeft();
        robot.turnLeft();
    }
};

int main() {
    vector<vector<int>> room = {
        {1, 1, 1, 1, 1, 0, 1, 1},
        {1, 1, 1, 1, 1, 0, 1, 1},
        {1, 0, 1, 1, 1, 1, 1, 1},
        {0, 0, 0, 1, 0, 0, 0, 0},
        {1, 1, 1, 1, 1, 1, 1, 1}};
    Robot robot(room, 1, 3);
    Solution().cleanRoom(robot);

    int open = 0;
    for (auto& row : room) {
        for (int v : row) {
            open += v;
        }
    }
    assert((int)robot.cleaned.size() == open);

    cout << "All tests passed!" << endl;
    return 0;
}
