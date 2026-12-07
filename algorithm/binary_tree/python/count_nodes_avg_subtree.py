"""
LeetCode 2265: Count Nodes Equal to Average of Subtree
https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/

Given the root of a binary tree, return the number of nodes where the value of
the node is equal to the average (floor division) of the values in its subtree.

Ex1:
Input: root = [4,8,5,0,1,null,6]
Output: 5

Ex2:
Input: root = [1]
Output: 1

Approaches:
    1. Post-order DFS returning (sum, count) per subtree.
       Time: O(n), Space: O(n) (recursion stack).
"""

from typing import Optional, Tuple


class TreeNode:
    def __init__(self, v: int):
        self.val = v
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


# Time: O(n), Space: O(n)
def helper(curr: Optional[TreeNode], res: list) -> Tuple[int, int]:
    # base case
    if not curr:
        return (0, 0)

    l = helper(curr.left, res)
    r = helper(curr.right, res)
    num_of_nodes = l[1] + r[1] + 1
    total = l[0] + r[0] + curr.val
    avg = total // num_of_nodes
    if avg == curr.val:
        res[0] += 1
    return (total, num_of_nodes)


def averageOfSubtree(root: Optional[TreeNode]) -> int:
    res = [0]
    helper(root, res)
    return res[0]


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

    assert averageOfSubtree(build([4, 8, 5, 0, 1, None, 6])) == 5
    assert averageOfSubtree(build([1])) == 1
    print("All tests passed.")
