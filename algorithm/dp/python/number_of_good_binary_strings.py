"""
LeetCode 2533: Number of Good Binary Strings
https://leetcode.com/problems/number-of-good-binary-strings/

Given minLength, maxLength, oneGroup and zeroGroup, a binary string is good if
its length is in [minLength, maxLength], the size of each block of consecutive
1's is a multiple of oneGroup, and the size of each block of consecutive 0's is
a multiple of zeroGroup (0 is a multiple of everything). Return the number of
good binary strings modulo 10^9 + 7.

Ex1:
Input: minLength = 2, maxLength = 3, oneGroup = 1, zeroGroup = 2
Output: 5

Ex2:
Input: minLength = 4, maxLength = 4, oneGroup = 4, zeroGroup = 3
Output: 1

Approaches:
    1. goodBinaryStrings: 1D DP where dp[i] = number of good binary strings of length i.
       Transition: dp[i] += dp[i - oneGroup] + dp[i - zeroGroup]. Sum dp[minLength..maxLength].
       Time: O(maxLength), Space: O(maxLength).
"""

# dp[i] means with length i, how many good binary strings we have.
# Time: O(max), Space: O(max)
def goodBinaryStrings(minLength: int, maxLength: int, oneGroup: int, zeroGroup: int) -> int:
    dp = [0] * (maxLength + 1)
    dp[0] = 1
    mod = 10**9 + 7

    for i in range(1, maxLength + 1):
        if i - oneGroup >= 0:
            dp[i] = (dp[i] + dp[i - oneGroup]) % mod
        if i - zeroGroup >= 0:
            dp[i] = (dp[i] + dp[i - zeroGroup]) % mod

    res = 0
    for i in range(minLength, maxLength + 1):
        res = (res + dp[i]) % mod

    return res


if __name__ == "__main__":
    assert goodBinaryStrings(2, 3, 1, 2) == 5
    assert goodBinaryStrings(4, 4, 4, 3) == 1
    print("All tests passed.")
