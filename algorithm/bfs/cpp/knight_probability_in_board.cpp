// https://leetcode.com/problems/knight-probability-in-chessboard/

// On an n x n chessboard, a knight starts at (row, column) and makes exactly k moves (each
// uniformly random among 8). Return the probability that the knight remains on the board.


#include <vector>
#include <queue>
#include <tuple>
#include <map>
#include <cmath>
#include <iostream>
#include <cassert>

using namespace std;

// Naive BFS (brute force, no memoization).
// Time: O(8^k), Space: O(8^k)
double knightProbabilityBFS(int n, int k, int row, int column) {
    if (k == 0) {
        return 1.0;
    }
    long long numOnBoard = 0;
    queue<tuple<int, int, int>> q;
    q.push({row, column, 0});
    int bfsMoves[8][2] = {{2, 1}, {1, 2}, {-1, 2}, {-2, 1}, {-2, -1}, {-1, -2}, {1, -2}, {2, -1}};
    while (!q.empty()) {
        auto [x, y, step] = q.front();
        q.pop();
        if (step == k) {
            numOnBoard++;
            continue;
        }
        for (auto& m : bfsMoves) {
            int tx = x + m[0], ty = y + m[1];
            if (tx < 0 || ty < 0 || tx >= n || ty >= n) {
                continue;
            }
            q.push({tx, ty, step + 1});
        }
    }
    return numOnBoard / pow(8, k);
}

// Memoized DFS (top-down DP).
// Time: O(n^2 * k), Space: O(n^2 * k)
const int moves[8][2] = {{-1, 2}, {1, 2}, {2, 1}, {2, -1}, {1, -2}, {-1, -2}, {-2, -1}, {-2, 1}};

// How many paths stay on board after `steps` from (x, y)
double dfs(int n, int steps, int x, int y, map<tuple<int, int, int>, double>& board) {
    if (steps == 0) {
        return 1;
    }

    auto key = make_tuple(x, y, steps);
    auto it = board.find(key);
    if (it != board.end()) {
        return it->second;
    }

    double res = 0;
    for (auto& m : moves) {
        int tx = x + m[0], ty = y + m[1];
        if (tx < 0 || tx >= n || ty < 0 || ty >= n) {
            continue;
        }
        res += dfs(n, steps - 1, tx, ty, board);
    }

    board[key] = res;
    return res;
}

double knightProbability(int n, int k, int row, int column) {
    map<tuple<int, int, int>, double> board;
    double total = dfs(n, k, row, column, board);
    return total / pow(8, k);
}

// Iterative level-by-level DP with 2D array.
// Time: O(k * n^2), Space: O(n^2)
double knightProbabilityIterative(int n, int k, int row, int column) {
    vector<vector<double>> current(n, vector<double>(n, 0.0));
    current[row][column] = 1.0;

    for (int s = 0; s < k; s++) {
        vector<vector<double>> next(n, vector<double>(n, 0.0));
        for (int x = 0; x < n; x++) {
            for (int y = 0; y < n; y++) {
                double prob = current[x][y];
                if (prob == 0.0) {
                    continue;
                }
                double share = prob / 8.0;
                for (auto& m : moves) {
                    int tx = x + m[0], ty = y + m[1];
                    if (tx >= 0 && tx < n && ty >= 0 && ty < n) {
                        next[tx][ty] += share;
                    }
                }
            }
        }
        current = next;
    }

    double sum = 0;
    for (auto& r : current) {
        for (double v : r) {
            sum += v;
        }
    }
    return sum;
}

int main() {
    assert(knightProbability(3, 2, 0, 0) == 0.0625);
    assert(knightProbability(3, 1, 0, 0) == 0.25);
    assert(knightProbability(1, 0, 0, 0) == 1.0);

    assert(knightProbabilityBFS(3, 2, 0, 0) == 0.0625);
    assert(knightProbabilityBFS(3, 1, 0, 0) == 0.25);
    assert(knightProbabilityBFS(1, 0, 0, 0) == 1.0);

    assert(fabs(knightProbabilityIterative(3, 2, 0, 0) - 0.0625) < 1e-9);
    assert(fabs(knightProbabilityIterative(3, 1, 0, 0) - 0.25) < 1e-9);
    assert(fabs(knightProbabilityIterative(1, 0, 0, 0) - 1.0) < 1e-9);

    cout << "All tests passed!" << endl;
    return 0;
}
