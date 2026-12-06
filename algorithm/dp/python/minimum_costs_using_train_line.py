"""
LeetCode 2361: Minimum Costs Using the Train Line
https://leetcode.com/problems/minimum-costs-using-the-train-line/

A train line has two routes, regular and express, both through the same n + 1
stops labeled 0..n. You start on the regular route at stop 0. regular[i] (1-indexed)
is the cost from stop i-1 to stop i on the regular route, express[i] likewise on
the express route. expressCost is the cost to transfer from regular to express
(paid every time you do so); transferring from express back to regular is free,
and staying on express has no extra cost. Return a 1-indexed array costs of
length n where costs[i] is the minimum cost to reach stop i from stop 0 (a stop
can be reached via either route).

Ex1:
Input: regular = [1,6,9,5], express = [5,2,3,10], expressCost = 8
Output: [1,7,14,19]

Ex2:
Input: regular = [11,5,13], express = [7,10,6], expressCost = 3
Output: [10,15,24]

Approaches:
    1. DP over two states per stop:
       reg[i] = min(reg[i-1], exp[i-1]) + regular[i]
       exp[i] = min(exp[i-1], reg[i-1] + expressCost) + express[i]
       Time: O(n), Space: O(n).
"""

# Time: O(n), Space: O(n)
def minimumCost(regular, express, expressCost):
    n = len(regular)
    if n == 0:
        return []

    reg = [0 for _ in range(n+1)]
    exp = [0 for _ in range(n+1)]

    exp[0] = expressCost

    for i in range(1, n+1):
        regCost = regular[i-1]
        expCost = express[i-1]
        reg[i] = min(reg[i-1]+regCost, exp[i-1]+regCost)
        exp[i] = min(exp[i-1]+expCost, reg[i-1]+expCost+expressCost)

    res = []
    for i in range(1, n+1):
        res.append(min(reg[i], exp[i]))

    return res


if __name__ == "__main__":
    assert minimumCost([1, 6, 9, 5], [5, 2, 3, 10], 8) == [1, 7, 14, 19]
    assert minimumCost([11, 5, 13], [7, 10, 6], 3) == [10, 15, 24]
    assert minimumCost([], [], 5) == []

    print("All tests passed.")
