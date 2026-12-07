"""
Move Zeros in a Binary Tree

Swap values within the tree so that every 0 is moved down into a subtree:
after swapping, no 0 node may have any non-zero node in its subtree. Only
values are swapped (structure is untouched), and a 0 can only be moved into
its own subtree.

Ex1:
Input: root = [1,0,2,3,null,0,0,null,null,4,5]  (in-order: 3 0 1 4 0 5 2 0)
Output: in-order: 0 3 1 0 4 5 2 0

Approaches:
    1. Recursive top-down swap — O(n) time, O(h) space for the recursion stack.
       At each node, if the current value is 0, swap it with the first non-null
       child (left first, then right), then recurse into both children so the
       0 keeps propagating downward until it reaches a leaf slot.
"""

from typing import Optional


class TreeNode:
    def __init__(self, v: int) -> None:
        self.val = v
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


def swap(root: Optional[TreeNode]) -> None:
    if not root:
        return

    need_swap = root.val == 0
    if root.left:
        if need_swap:
            root.val = root.left.val
            root.left.val = 0
            need_swap = False

        swap(root.left)

    if root.right:
        if need_swap:
            root.val = root.right.val
            root.right.val = 0

        swap(root.right)


def swap_zero(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None

    swap(root)
    return root


def print_tree(root: Optional[TreeNode]) -> None:
    if not root:
        return

    print_tree(root.left)
    print(root.val, end=" ")
    print_tree(root.right)


if __name__ == "__main__":
    def inorder(n, out):
        if n:
            inorder(n.left, out)
            out.append(n.val)
            inorder(n.right, out)
        return out

    root = TreeNode(1)
    root.left = TreeNode(0)
    root.left.left = TreeNode(3)
    root.right = TreeNode(2)
    root.right.left = TreeNode(0)
    root.right.right = TreeNode(0)
    root.right.left.left = TreeNode(4)
    root.right.left.right = TreeNode(5)

    assert inorder(root, []) == [3, 0, 1, 4, 0, 5, 2, 0]
    res = swap_zero(root)
    assert inorder(res, []) == [0, 3, 1, 0, 4, 5, 2, 0]
    assert swap_zero(None) is None
    print("All tests passed.")
