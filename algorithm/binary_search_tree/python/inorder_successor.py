"""
LeetCode 285: Inorder Successor in BST
https://leetcode.com/problems/inorder-successor-in-bst/

Given the root of a BST and a node p, return the in-order successor of p
(the node with the smallest key strictly greater than p.val), or None if
there is none.

Ex1:
Input: root = [2,1,3], p = 1
Output: 2

Ex2:
Input: root = [5,3,6,2,4,null,null,1], p = 6
Output: null

Approaches:
    1. inorderSuccessor: Iterative BST walk exploiting the BST property.
       Time: O(h), Space: O(1), where h is the tree height.
"""

class TreeNode:
    def __init__(self, v: int):
        self.val = v
        self.left: "TreeNode | None" = None
        self.right: "TreeNode | None" = None


def inorderSuccessor(root: "TreeNode | None", p: "TreeNode | None") -> "TreeNode | None":
    if root is None or p is None:
        return None

    suc: "TreeNode | None" = None
    while root is not None:
        if root.val <= p.val:
            root = root.right
        else:
            suc = root
            root = root.left

    return suc


if __name__ == "__main__":
    root = TreeNode(2)
    root.left = TreeNode(1)
    root.right = TreeNode(3)
    assert inorderSuccessor(root, root.left) is root
    assert inorderSuccessor(root, root).val == 3
    assert inorderSuccessor(root, root.right) is None

    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(6)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.left.left.left = TreeNode(1)
    assert inorderSuccessor(root, root.right) is None
    assert inorderSuccessor(root, root.left.right).val == 5
    print("All tests passed.")
