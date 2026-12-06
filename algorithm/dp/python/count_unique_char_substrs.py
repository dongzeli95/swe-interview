"""
LeetCode 828: Count Unique Characters of All Substrings of a Given String
https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string/

Let countUniqueChars(s) return the number of characters that appear exactly once
in s (e.g. "LEETCODE" -> 5: L, T, C, O, D). Given a string s of uppercase
letters, return the sum of countUniqueChars(t) over all substrings t of s
(repeated substrings are counted separately).

Ex1:
Input: s = "ABC"
Output: 10

Ex2:
Input: s = "ABA"
Output: 8

Ex3:
Input: s = "LEETCODE"
Output: 92

Approaches:
    1. uniqueLetterString: for each character occurrence, count how many substrings
       it contributes to as a unique character by tracking the last two occurrence
       indices per character. Time: O(n), Space: O(1) (fixed 26-letter alphabet).
"""

def uniqueLetterString(S: str) -> int:
    res = 0
    n = len(S)
    M = 10**9 + 7
    idx = [[-1, -1] for _ in range(26)]
    for i in range(n):
        c = ord(S[i]) - ord('A')
        res = (res + (i - idx[c][1]) * (idx[c][1] - idx[c][0]) % M) % M
        idx[c][0] = idx[c][1]
        idx[c][1] = i
    for c in range(26):
        res = (res + (n - idx[c][1]) * (idx[c][1] - idx[c][0]) % M) % M
    return res


if __name__ == "__main__":
    assert uniqueLetterString("ABC") == 10
    assert uniqueLetterString("ABA") == 8
    assert uniqueLetterString("LEETCODE") == 92
    print("All tests passed.")
