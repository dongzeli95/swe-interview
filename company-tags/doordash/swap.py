"""
DoorDash: String Swap and Anagram Steps

Part 1 (LeetCode 1790): given two equal-length strings, return True if they can
be made equal by at most one swap of two characters in exactly one string.

    "bank", "kanb"     -> True
    "attack", "defend" -> False
    "kelb", "kelb"     -> True

Part 2 (LeetCode 1347): given s and t of equal length, return the minimum
number of single-character replacements in t to make t an anagram of s.

    s="bab", t="aba"            -> 1
    s="leetcode", t="practice"  -> 5
    s="anagram", t="mangaar"    -> 0

Approaches:
1. Part 1: the strings must be anagrams (same letter counts) and differ in
   exactly 0 or 2 positions.
   Time: O(n), Space: O(1) for 26 letters.
2. Part 2: count characters of s minus characters of t; the sum of the
   positive differences is the number of replacements needed.
   Time: O(n), Space: O(1) for 26 letters.
"""
from collections import Counter


def are_almost_equal(a, b):
    if len(a) != len(b):
        return False
    if Counter(a) != Counter(b):
        return False
    diff = sum(1 for x, y in zip(a, b) if x != y)
    return diff == 0 or diff == 2


def min_steps(s, t):
    cnt = Counter(s)
    cnt.subtract(t)
    return sum(v for v in cnt.values() if v > 0)


if __name__ == "__main__":
    assert are_almost_equal("bank", "kanb") is True
    assert are_almost_equal("attack", "defend") is False
    assert are_almost_equal("kelb", "kelb") is True
    assert are_almost_equal("abc", "abcd") is False
    assert are_almost_equal("abcd", "badc") is False

    assert min_steps("bab", "aba") == 1
    assert min_steps("leetcode", "practice") == 5
    assert min_steps("anagram", "mangaar") == 0

    print("All tests passed.")
