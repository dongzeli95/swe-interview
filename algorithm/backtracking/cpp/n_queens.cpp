// https://leetcode.com/problems/n-queens/

// The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.

// Given an integer n, return all distinct solutions to the n-queens puzzle. 
// You may return the answer in any order.

// Each solution contains a distinct board configuration of the n-queens' placement, where 'Q' and '.' both indicate a queen and an empty space, respectively.

// Ex1:
// Input: n = 4
// Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
// Explanation: There exist two distinct solutions to the 4-queens puzzle as shown above

// Ex2:
// Input: n = 1
// Output: [["Q"]]

// Q...
// ...Q
// .Q..
// ..Q.


#include <vector>
#include <string>
#include <iostream>
#include <cassert>

using namespace std;

// Time: O(N!), Space: O(N^2)
void updateMark(vector<vector<bool>>& mark, int row, int col, int n) {
    // Invalidate the same column after row.
    for (int j = row + 1; j < n; j++) {
        mark[j][col] = false;
    }

    // left diagonal
    int c = col - 1, r = row + 1;
    while (c >= 0 && r < n) {
        mark[r][c] = false;
        r++;
        c--;
    }

    // right diagonal
    c = col + 1;
    r = row + 1;
    while (c < n && r < n) {
        mark[r][c] = false;
        r++;
        c++;
    }
}

void dfs(int n, int row, vector<string>& board, vector<vector<bool>> mark, vector<vector<string>>& res) {
    if (row == n) {
        res.push_back(board);
        return;
    }

    for (int i = 0; i < n; i++) {
        if (!mark[row][i]) {
            continue;
        }

        board[row][i] = 'Q';
        vector<vector<bool>> next = mark;  // copy, so mark is untouched on backtrack
        updateMark(next, row, i, n);
        dfs(n, row + 1, board, next, res);
        board[row][i] = '.';
    }
}

vector<vector<string>> solveNQueens(int n) {
    vector<string> board(n, string(n, '.'));
    vector<vector<bool>> mark(n, vector<bool>(n, true));
    vector<vector<string>> res;
    dfs(n, 0, board, mark, res);
    return res;
}

int main() {
    vector<vector<string>> res = solveNQueens(4);
    assert(res.size() == 2);
    assert((res[0] == vector<string>{".Q..", "...Q", "Q...", "..Q."}));
    assert((res[1] == vector<string>{"..Q.", "Q...", "...Q", ".Q.."}));

    res = solveNQueens(1);
    assert(res.size() == 1);
    assert((res[0] == vector<string>{"Q"}));

    cout << "All tests passed!" << endl;
    return 0;
}
