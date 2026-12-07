"""
DoorDash: Menu Tree Diff

A merchant menu is a tree of nodes keyed by a unique string, each carrying a
value and an active flag. Given the existing menu and the newly submitted menu,
count the changed nodes. A node counts as changed when its value or active
status differs, when it is newly added, or when it was removed (removed nodes
and whole removed/added subtrees count every node in them).

    Existing: a(1,T) -> [b(2,T) -> [d(4,T), e(5,T)], c(3,T) -> [f(6,T)]]
    New:      a(1,T) -> c(3,F) -> f(66,T)
    -> 5   (b, d, e removed; c's status and f's value changed)

    Existing: a -> [b -> [d, e], c -> [g(7,T)]]
    New:      a -> [b -> [d, e, f(6,T)], c -> [g(7,F)]]
    -> 2   (f added, g deactivated)

Follow up (not implemented in the original): output the changed nodes.

Approaches:
1. Precompute subtree sizes per key for both trees. Recursively compare nodes
   with the same key: add 1 if value/status differs, match children by key,
   add the whole subtree size for children present on only one side.
   Time: O(n), Space: O(n).
"""


class Node:
    def __init__(self, key, val, is_active=True):
        self.key = key
        self.val = val
        self.is_active = is_active
        self.children = []

    def add_child(self, node):
        self.children.append(node)


def _count(node, sizes):
    """Fill sizes[key] = number of nodes in the subtree rooted at node."""
    if node is None:
        return 0
    total = 1 + sum(_count(child, sizes) for child in node.children)
    sizes[node.key] = total
    return total


def _find_diff(old, new, om, nm):
    if old is None and new is None:
        return 0
    if old is None or new is None or old.key != new.key:
        return (om[old.key] if old else 0) + (nm[new.key] if new else 0)

    res = 1 if (old.val != new.val or old.is_active != new.is_active) else 0

    m2 = {c.key: c for c in new.children}
    for child in old.children:
        if child.key not in m2:
            res += om[child.key]
        else:
            res += _find_diff(child, m2.pop(child.key), om, nm)
    for child in m2.values():
        res += nm[child.key]
    return res


def diff(old_menu, new_menu):
    """Number of changed nodes between the two menu trees."""
    om, nm = {}, {}
    _count(old_menu, om)
    _count(new_menu, nm)
    return _find_diff(old_menu, new_menu, om, nm)


if __name__ == "__main__":
    # Example 1 (the C++ passes the trimmed tree first; node counts are symmetric
    # for this example, so the answer is 5 either way).
    a, b, c, d, e, f = (Node(k, v) for k, v in zip("abcdef", [1, 2, 3, 4, 5, 6]))
    a.add_child(b)
    a.add_child(c)
    b.add_child(d)
    b.add_child(e)
    c.add_child(f)

    a1, c1, f1 = Node("a", 1), Node("c", 3, False), Node("f", 66)
    a1.add_child(c1)
    c1.add_child(f1)
    assert diff(a1, a) == 5
    assert diff(a, a1) == 5

    # Example 2
    a3, b3, c3, d3, e3, g3 = (Node(k, v) for k, v in zip("abcdeg", [1, 2, 3, 4, 5, 7]))
    a3.add_child(b3)
    a3.add_child(c3)
    b3.add_child(d3)
    b3.add_child(e3)
    c3.add_child(g3)

    a4, b4, c4, d4, e4, f4 = (Node(k, v) for k, v in zip("abcdef", [1, 2, 3, 4, 5, 6]))
    g4 = Node("g", 7, False)
    a4.add_child(b4)
    a4.add_child(c4)
    b4.add_child(d4)
    b4.add_child(e4)
    b4.add_child(f4)
    c4.add_child(g4)
    assert diff(a4, a3) == 2

    assert diff(None, None) == 0
    assert diff(a3, a3) == 0

    print("All tests passed.")
