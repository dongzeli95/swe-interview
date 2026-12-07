"""
LeetCode 2131: Longest Palindrome by Concatenating Two Letter Words
https://leetcode.com/problems/longest-palindrome-by-concatenating-two-letter-words/

Given an array of strings `words` where each word has exactly two lowercase
letters, select some elements and concatenate them in any order to form a
palindrome. Return the length of the longest palindrome, or 0 if none.

Ex1:
Input: words = ["lc","cl","gg"]
Output: 6

Ex2:
Input: words = ["ab","ty","yt","lc","cl","ab"]
Output: 8

Ex3:
Input: words = ["cc","ll","xx"]
Output: 2

Approaches:
    1. Hash map pairing (reversed + identical counts). Pair each word with its
       reverse for the two sides; one leftover identical word (e.g. "gg") can
       go in the middle. Time: O(n), Space: O(n).
"""

from collections import defaultdict
from typing import List


def is_identical(word: str) -> bool:
    return word[0] == word[1]


def reverse_word(word: str) -> str:
    return word[1] + word[0]


# Time: O(n), Space: O(n)
# Intuition: We need to find pairs of words to put on either side of the string.
# We can also put odd numbers of identical words in the middle of the palindrome string.
def longestPalindrome(words: List[str]) -> int:
    reversed_counts = defaultdict(int)
    identical_counts = defaultdict(int)

    res = 0
    for word in words:
        rev = reverse_word(word)
        if reversed_counts[rev] > 0:
            res += 4
            reversed_counts[rev] -= 1
            if is_identical(word):
                identical_counts[word] -= 1
        else:
            reversed_counts[word] += 1
            if is_identical(word):
                identical_counts[word] += 1

    mx = 0
    for count in identical_counts.values():
        mx = max(mx, count)

    res += mx * 2
    return res


if __name__ == "__main__":
    assert longestPalindrome(["lc", "cl", "gg"]) == 6
    assert longestPalindrome(["ab", "ty", "yt", "lc", "cl", "ab"]) == 8
    assert longestPalindrome(["cc", "ll", "xx"]) == 2
    print("All tests passed.")
