"""
LeetCode 979: Distribute Coins in Binary Tree
https://leetcode.com/problems/distribute-coins-in-binary-tree/

You are given the root of a binary tree with n nodes where each node has
node.val coins. There are n coins in total throughout the whole tree. In one
move, we may choose two adjacent nodes and move one coin from one node to
another. Return the minimum number of moves required to make every node have
exactly one coin.

Ex1:
Input: root = [3,0,0]
Output: 2

Ex2:
Input: root = [0,3,0]
Output: 3

Approaches:
    1. DFS post-order returning subtree excess (coins - nodes).
       Time: O(N), Space: O(H) where H is the tree height.
"""

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0,
                 left: Optional["TreeNode"] = None,
                 right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Time: O(N), Space: O(H)
    def distributeCoins(self, r: Optional[TreeNode]) -> int:
        self.moves = 0

        def traverse(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            left = traverse(node.left)
            right = traverse(node.right)
            self.moves += abs(left) + abs(right)
            return node.val + left + right - 1

        traverse(r)
        return self.moves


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

    assert Solution().distributeCoins(build([3, 0, 0])) == 2
    assert Solution().distributeCoins(build([0, 3, 0])) == 3
    assert Solution().distributeCoins(build([1])) == 0
    print("All tests passed.")
