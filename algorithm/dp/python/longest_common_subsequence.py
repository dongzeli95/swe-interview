"""
LeetCode 1143: Longest Common Subsequence
https://leetcode.com/problems/longest-common-subsequence/

Given two strings text1 and text2, return the length of their longest common
subsequence. If there is no common subsequence, return 0. A subsequence is a
string generated from the original by deleting some characters (possibly none)
without changing the relative order of the remaining characters.

Ex1:
Input: text1 = "abcde", text2 = "ace"
Output: 3

Ex2:
Input: text1 = "abc", text2 = "abc"
Output: 3

Ex3:
Input: text1 = "abc", text2 = "def"
Output: 0

Approaches:
    1. Bottom-up 2D DP where dp[i][j] = LCS of s[:i] and t[:j].
       Time: O(m * n), Space: O(m * n).
"""

def longestCommonSubsequence(s: str, t: str) -> int:
    if not s or not t:
        return 0

    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    dp[0][0] = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

            if s[i - 1] == t[j - 1]:
                dp[i][j] = max(dp[i][j], 1 + dp[i - 1][j - 1])

    return dp[m][n]


if __name__ == "__main__":
    # print(longestCommonSubsequence("abcde", "ace"))
    assert longestCommonSubsequence("abcde", "ace") == 3
    assert longestCommonSubsequence("abc", "abc") == 3
    assert longestCommonSubsequence("abc", "def") == 0
    print("All tests passed.")
