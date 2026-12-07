"""
Instacart / LeetCode 44: Wildcard Matching

Given an input string s and a pattern p, implement wildcard matching where
'?' matches any single character and '*' matches any sequence of characters
(including the empty one). The match must cover the entire string.

    s = "aa", p = "a"   -> False
    s = "aa", p = "*"   -> True
    s = "cb", p = "?a"  -> False

Variant (find_match_indices): for every prefix s[0..i) that fully matches the
whole pattern, report where that match starts. Since the pattern is anchored
at the start of s, every reported start index is 0 (this mirrors the C++
experiment, which stores the start index in the DP table).

    find_match_indices("aa", "a")  -> [0]   (the prefix "a" matches)
    find_match_indices("aa", "*")  -> [0, 0]

Approaches:
1. 2D DP: dp[i][j] is True when s[:i] matches p[:j]. A '*' either consumes one
   more character of s (dp[i-1][j]) or matches empty (dp[i][j-1]); otherwise
   the characters must be equal or the pattern char must be '?'.
   Time: O(m * n), Space: O(m * n).
"""


def is_match(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
            else:
                dp[i][j] = (s[i - 1] == p[j - 1] or p[j - 1] == "?") and dp[i - 1][j - 1]
    return dp[m][n]


def find_match_indices(s, p):
    m, n = len(s), len(p)
    # dp[i][j] = start index of the match if s[:i] matches p[:j], else -1
    dp = [[-1] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0
    for j in range(1, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                if dp[i - 1][j] != -1 or dp[i][j - 1] != -1:
                    dp[i][j] = dp[i - 1][j] if dp[i - 1][j] != -1 else dp[i][j - 1]
            elif s[i - 1] == p[j - 1] or p[j - 1] == "?":
                if dp[i - 1][j - 1] != -1:
                    dp[i][j] = dp[i - 1][j - 1]
    return [dp[i][n] for i in range(1, m + 1) if dp[i][n] != -1]


if __name__ == "__main__":
    assert is_match("aa", "a") is False
    assert is_match("aa", "*") is True
    assert is_match("cb", "?a") is False
    assert is_match("adceb", "*a*b") is True
    assert is_match("", "***") is True
    assert is_match("acdcb", "a*c?b") is False

    assert find_match_indices("aa", "a") == [0]
    assert find_match_indices("aa", "*") == [0, 0]
    assert find_match_indices("cb", "?a") == []

    print("All tests passed.")
