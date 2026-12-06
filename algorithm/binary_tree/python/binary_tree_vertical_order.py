"""
LeetCode 314: Binary Tree Vertical Order Traversal
https://leetcode.com/problems/binary-tree-vertical-order-traversal/

Given the root of a binary tree, return the vertical order traversal of its
nodes' values (from top to bottom, column by column). If two nodes are in the
same row and column, the order should be from left to right.

Ex1:
Input: root = [3,9,20,null,null,15,7]
Output: [[9],[3,15],[20],[7]]

Ex2:
Input: root = [3,9,8,4,0,1,7]
Output: [[4],[9],[3,0,1],[8],[7]]

Approaches:
    1. verticalOrder: BFS with (node, column) pairs, tracking min/max column.
       Time: O(n), Space: O(n)
"""

from collections import defaultdict, deque
from typing import List, Optional


class TreeNode:
    def __init__(self, v: int):
        self.val: int = v
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


# Time: O(n), Space: O(n)
def verticalOrder(root: Optional[TreeNode]) -> List[List[int]]:
    if not root:
        return []

    q: deque = deque()
    m: dict = defaultdict(list)
    q.append((root, 0))

    mn, mx = float("inf"), float("-inf")
    while q:
        s = len(q)
        for _ in range(s):
            n, vertical = q.popleft()
            mn = min(vertical, mn)
            mx = max(vertical, mx)

            m[vertical].append(n.val)

            if n.left:
                q.append((n.left, vertical - 1))
            if n.right:
                q.append((n.right, vertical + 1))

    res: List[List[int]] = []
    for i in range(int(mn), int(mx) + 1):
        res.append(m[i])

    return res


if __name__ == "__main__":
    def build(vals):
        nodes = [None if v is None else TreeNode(v) for v in vals]
        kids = iter(nodes[1:])
        for n in nodes:
            if n is None:
                continue
            n.left = next(kids, None)
            n.right = next(kids, None)
        return nodes[0] if nodes else None

    assert verticalOrder(build([3, 9, 20, None, None, 15, 7])) == [[9], [3, 15], [20], [7]]
    assert verticalOrder(build([3, 9, 8, 4, 0, 1, 7])) == [[4], [9], [3, 0, 1], [8], [7]]
    assert verticalOrder(None) == []
    print("All tests passed.")
