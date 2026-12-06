"""
Google: Build a Huffman (Prefix) Tree from Code Lengths

ZIP stores a prefix tree as a mapping byte-value -> bit-length. To make the
mapping describe exactly one tree:
  1. Values appear only at leaves.
  2. Short paths are to the left of long paths.
  3. Within the same length, smaller values appear to the left.
Reading a 0 bit goes left, a 1 bit goes right.

Given the mapping, construct the tree.

    {'e': 1, 'b': 2, 'z': 2}

           *
          / \\
         e   *
            / \\
           b   z

Approaches:
1. Bottom-up merge with a priority queue (as in the C++ solution): the node
   with the longest code has the highest priority; repeatedly pop two nodes,
   join them under a new internal node '*' and push it back. Each merge lifts
   the deepest pair one level up. Within one level, leaves come before
   internal nodes (short paths to the left) and leaves are ordered by
   character. The C++ gave every internal node length 0, which only works for
   shallow trees such as the example; here a merged node gets length - 1 so it
   competes with the leaves of its own level.
   Time: O(n log n), Space: O(n).
"""
import heapq
from itertools import count


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(encoding):
    """encoding: dict char -> code length. Returns the root TreeNode."""
    tie = count()  # keeps heap comparisons away from TreeNode objects
    heap = []
    for ch, length in encoding.items():
        # Longest code first, then smaller character first.
        heapq.heappush(heap, (-length, 0, ch, next(tie), TreeNode(ch)))

    while len(heap) > 1:
        neg_len, _, _, _, left = heapq.heappop(heap)
        right = heapq.heappop(heap)[4]
        node = TreeNode("*")
        node.left, node.right = left, right
        # Internal nodes sort after leaves of the same length, in creation order.
        heapq.heappush(heap, (neg_len + 1, 1, "", next(tie), node))

    return heap[0][4] if heap else None


def get_codes(root):
    """Return {char: bit string} for every leaf."""
    codes = {}

    def walk(node, path):
        if node is None:
            return
        if node.left is None and node.right is None:
            codes[node.data] = path
            return
        walk(node.left, path + "0")
        walk(node.right, path + "1")

    walk(root, "")
    return codes


def print_tree(root, prefix=""):
    """Render the tree as text lines (same format as the C++ printTree)."""
    if root is None:
        return []
    is_leaf = root.left is None and root.right is None
    lines = [prefix + ("|__ " if is_leaf else "|-- ") + root.data]
    child_prefix = prefix + ("    " if is_leaf else "|   ")
    lines += print_tree(root.left, child_prefix)
    lines += print_tree(root.right, child_prefix)
    return lines


if __name__ == "__main__":
    root = build_tree({"e": 1, "b": 2, "z": 2})
    assert root.left.data == "e"
    assert root.right.left.data == "b" and root.right.right.data == "z"
    assert print_tree(root) == [
        "|-- *",
        "|   |__ e",
        "|   |-- *",
        "|   |   |__ b",
        "|   |   |__ z",
    ]

    assert get_codes(build_tree({"e": 1, "b": 2, "z": 2})) == {"e": "0", "b": "10", "z": "11"}
    assert get_codes(build_tree({"d": 2, "c": 2, "b": 2, "a": 2})) == {
        "a": "00", "b": "01", "c": "10", "d": "11",
    }
    assert get_codes(build_tree({"a": 1, "b": 2, "c": 3, "d": 3})) == {
        "a": "0", "b": "10", "c": "110", "d": "111",
    }

    print("All tests passed.")
