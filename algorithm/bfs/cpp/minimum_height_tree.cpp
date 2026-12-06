// https://leetcode.com/problems/minimum-height-trees/

// A tree is an undirected graph in which any two vertices are connected by exactly one path. In other words, any connected graph without simple cycles is a tree.
// Given a tree of n nodes labelled from 0 to n - 1, and an array of n - 1 edges where edges[i] = [ai, bi] indicates that there is an undirected edge between the two nodes ai and bi in the tree, you can choose any node of the tree as the root. When you select a node x as the root, the result tree has height h. Among all possible rooted trees, those with minimum height (i.e. min(h))  are called minimum height trees (MHTs).
// Return a list of all MHTs' root labels. You can return the answer in any order.
// The height of a rooted tree is the number of edges on the longest downward path between the root and a leaf.

// Ex1:
// Input: n = 4, edges = [[1,0],[1,2],[1,3]]
// Output: [1]
// Explanation: As shown, the height of the tree is 1 when the root is the node with label 1 which is the only MHT.

// Ex2:
// Input: n = 6, edges = [[3,0],[3,1],[3,2],[3,4],[5,4]]
// Output: [3,4]


#include <vector>
#include <queue>
#include <algorithm>
#include <iostream>
#include <cassert>

using namespace std;

// Pattern: leaf-peeling BFS on undirected tree.
// Time: O(n), Space: O(n)
vector<int> minHeightTree(int n, vector<vector<int>>& edges) {
    if (n == 1) {
        return {0};
    }

    vector<vector<int>> graph(n);
    for (auto& e : edges) {
        graph[e[0]].push_back(e[1]);
        graph[e[1]].push_back(e[0]);
    }

    vector<int> branches(n);
    queue<int> q;
    for (int i = 0; i < n; i++) {
        branches[i] = graph[i].size();
        if (branches[i] == 1) {
            q.push(i);
        }
    }

    int remaining = n;
    while (remaining > 2) {
        int s = q.size();
        remaining -= s;
        for (int i = 0; i < s; i++) {
            int curr = q.front();
            q.pop();
            for (int j : graph[curr]) {
                branches[j]--;
                if (branches[j] == 1) {
                    q.push(j);
                }
            }
        }
    }

    vector<int> res;
    while (!q.empty()) {
        res.push_back(q.front());
        q.pop();
    }
    return res;
}

int main() {
    vector<vector<int>> edges = {{1, 0}, {1, 2}, {1, 3}};
    vector<int> res = minHeightTree(4, edges);
    assert((res == vector<int>{1}));

    edges = {{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}};
    res = minHeightTree(6, edges);
    sort(res.begin(), res.end());
    assert((res == vector<int>{3, 4}));

    cout << "All tests passed!" << endl;
    return 0;
}
