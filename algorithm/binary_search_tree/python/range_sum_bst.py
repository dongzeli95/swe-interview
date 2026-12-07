"""
LeetCode 938: Range Sum of BST
https://leetcode.com/problems/range-sum-of-bst/

Given the root node of a binary search tree and two integers low and high,
return the sum of values of all nodes with a value in the inclusive range
[low, high].

Ex1:
Input: root = [10,5,15,3,7,null,18], low = 7, high = 15
Output: 32

Ex2:
Input: root = [10,5,15,3,7,13,18,1,null,6], low = 6, high = 10
Output: 23

Approaches:
    1. Recursive DFS traversal: visit every node, add to accumulator when the
       value falls within [low, high]. Time: O(n), Space: O(h) recursion stack.
"""

from typing import Optional


class TreeNode:
    def __init__(self, v: int):
        self.val: int = v
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


def helper(root: Optional[TreeNode], res: list, low: int, high: int) -> None:
    if not root:
        return

    if low <= root.val <= high:
        res[0] += root.val

    helper(root.left, res, low, high)
    helper(root.right, res, low, high)


def rangeSumBST(root: Optional[TreeNode], low: int, high: int) -> int:
    res = [0]
    helper(root, res, low, high)
    return res[0]


if __name__ == "__main__":
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(7)
    root.right.right = TreeNode(18)
    assert rangeSumBST(root, 7, 15) == 32

    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(7)
    root.right.left = TreeNode(13)
    root.right.right = TreeNode(18)
    root.left.left.left = TreeNode(1)
    root.left.right.left = TreeNode(6)
    assert rangeSumBST(root, 6, 10) == 23
    print("All tests passed.")
