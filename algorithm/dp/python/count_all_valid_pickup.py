"""
LeetCode 1359: Count All Valid Pickup and Delivery Options
https://leetcode.com/problems/count-all-valid-pickup-and-delivery-options/

Given n orders, each has a pickup (P_i) and a delivery (D_i), count all valid
pickup/delivery sequences such that delivery(i) is always after pickup(i).
Since the answer may be large, return it modulo 10^9 + 7.

Ex1:
Input: n = 1
Output: 1

Ex2:
Input: n = 2
Output: 6

Ex3:
Input: n = 3
Output: 90

Intuition: When adding the n-th order to a valid sequence of (n-1) orders
(which has 2*(n-1) items), we can:
  1. Insert the pickup at any of 2*(n-1)+1 positions.
  2. Then insert the delivery after the pickup. If pickup goes in slot k
     (1-indexed), delivery has 2*(n-1)+1 - (k-1) options.
Summing over k from 1..2*(n-1)+1 gives 1+2+...+(2n-1) = n*(2n-1).
Therefore: dp[i] = dp[i-1] * i * (2*i - 1).

Approaches:
    1. countOrders: bottom-up DP with 1D array. Time: O(n), Space: O(n).
"""

# Time: O(n), Space: O(n) -> O(1)
def countOrders(n: int) -> int:
    dp = [0] * (n + 1)
    dp[1] = 1

    mod = 10**9 + 7

    for i in range(2, n + 1):
        dp[i] = dp[i - 1]
        dp[i] *= i
        dp[i] = dp[i] % mod
        dp[i] *= (2 * i - 1)
        dp[i] = dp[i] % mod

    return dp[n]


if __name__ == "__main__":
    assert countOrders(1) == 1
    assert countOrders(2) == 6
    assert countOrders(3) == 90
    print("All tests passed.")
