"""
LeetCode 104: Maximum Depth of Binary Tree
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Given the root of a binary tree, return its maximum depth.

Ex1:
Input: root = [3,9,20,null,null,15,7]
Output: 3

Ex2:
Input: root = [1,null,2]
Output: 2

Approaches:
    1. Recursive DFS -- Time: O(n), Space: O(h) where h is tree height.
"""


class TreeNode:
    def __init__(self, v: int):
        self.val = v
        self.left = None
        self.right = None


def maxDepth(root: TreeNode) -> int:
    if not root:
        return 0

    if not root.left and not root.right:
        return 1

    return 1 + max(maxDepth(root.left), maxDepth(root.right))


if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    assert maxDepth(root) == 3

    root2 = TreeNode(1)
    root2.right = TreeNode(2)
    assert maxDepth(root2) == 2
    assert maxDepth(None) == 0
    print("All tests passed.")
