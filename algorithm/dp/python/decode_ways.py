"""
LeetCode 91: Decode Ways
https://leetcode.com/problems/decode-ways/

A message containing letters from A-Z can be encoded into numbers using the
mapping 'A' -> "1", 'B' -> "2", ..., 'Z' -> "26". To decode, digits must be
grouped and mapped back to letters (e.g. "11106" -> "AAJF" via 1 1 10 6, or
"KJF" via 11 10 6; the grouping 1 11 06 is invalid since "06" != "6").
Given a string s of digits, return the number of ways to decode it.

Ex1:
Input: s = "12"
Output: 2

Ex2:
Input: s = "226"
Output: 3

Ex3:
Input: s = "06"
Output: 0

Approaches:
    1. numOfDecodes: bottom-up DP with a length-(n+1) table. Time: O(n), Space: O(n).
    2. numOfDecodesConstantMemory: bottom-up DP rolling two variables.
       Time: O(n), Space: O(1).
"""

# Time: O(n), Space: O(n)
def numOfDecodes(s: str) -> int:
    if not s:
        return 0

    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for j in range(1, 27):
            curr = str(j)
            length = len(curr)
            if i - length >= 0 and s[i - length:i] == curr:
                dp[i] += dp[i - length]

    return dp[n]


# Time: O(n), Space: O(1)
def numOfDecodesConstantMemory(s: str) -> int:
    if not s:
        return 0

    n = len(s)
    prev2, prev1 = 0, 1

    for i in range(1, n + 1):
        num_of_ways = 0
        for j in range(1, 27):
            curr = str(j)
            length = len(curr)
            if i - length >= 0 and s[i - length:i] == curr:
                num_of_ways += prev2 if length == 2 else prev1

        prev2 = prev1
        prev1 = num_of_ways

    return prev1


if __name__ == "__main__":
    for f in (numOfDecodes, numOfDecodesConstantMemory):
        assert f("12") == 2
        assert f("226") == 3
        assert f("06") == 0

    print("All tests passed.")
