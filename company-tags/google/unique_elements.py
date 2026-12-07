"""
Google: Non-Overlapping Elements of Two Lists

Given two lists l1 and l2 (numbers or strings), return two lists: the elements
that appear in l1 but not in l2, and the elements that appear in l2 but not in
l1. Order is preserved; duplicates of a non-overlapping element are kept (an
element is dropped only if it occurs in both lists).

    l1 = [1, 2, 3, 4, 5], l2 = [2, 3, 4, 6, 7]  ->  [1, 5], [6, 7]

Approaches:
1. Hash set of l1, collect the elements of l2 that also appear in l1 (the
   overlap), then filter both lists against the overlap.
   Time: O(m + n), Space: O(m + n).
"""


def get_non_overlaps(l1, l2):
    l1_set = set(l1)
    overlap = {x for x in l2 if x in l1_set}
    return [x for x in l1 if x not in overlap], [x for x in l2 if x not in overlap]


if __name__ == "__main__":
    assert get_non_overlaps([1, 2, 3, 4, 5], [2, 3, 4, 6, 7]) == ([1, 5], [6, 7])
    assert get_non_overlaps(["a", "b"], ["b", "c"]) == (["a"], ["c"])
    assert get_non_overlaps([], [1]) == ([], [1])
    assert get_non_overlaps([1, 1, 2], [2]) == ([1, 1], [])
    print("All tests passed.")
