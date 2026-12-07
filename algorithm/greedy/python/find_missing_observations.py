"""
LeetCode 2028: Find Missing Observations
https://leetcode.com/problems/find-missing-observations/

You have observations of n + m 6-sided dice rolls with values 1..6. n of them
are missing; you are given the m known rolls and the mean of all n + m rolls.
Return an array of the n missing rolls such that the mean is exactly `mean`,
or an empty array if impossible. Any valid answer is accepted.

Ex1:
Input: rolls = [3,2,4,3], mean = 4, n = 2
Output: [6,6]

Ex2:
Input: rolls = [1,5,6], mean = 3, n = 4
Output: [2,3,2,2]

Ex3:
Input: rolls = [1,2,3,4], mean = 6, n = 4
Output: []

Approaches:
    1. missingRolls: Compute the required missing sum, distribute it evenly
       across n dice, and add 1 to the first `rem` entries.
       Time: O(n), Space: O(n).
"""

from typing import List


# Time: O(n), Space: O(n)
def missingRolls(rolls: List[int], mean: int, n: int) -> List[int]:
    cur_sum = sum(rolls)
    m = len(rolls)
    missing_sum = mean * (n + m) - cur_sum
    if missing_sum < n or missing_sum > 6 * n:
        return []

    part, rem = divmod(missing_sum, n)
    ans = [part] * n
    for i in range(rem):
        ans[i] += 1
    return ans


if __name__ == "__main__":
    assert missingRolls([3, 2, 4, 3], 4, 2) == [6, 6]
    r = missingRolls([1, 5, 6], 3, 4)
    assert len(r) == 4 and all(1 <= x <= 6 for x in r)
    assert (sum(r) + 12) == 3 * 7
    assert missingRolls([1, 2, 3, 4], 6, 4) == []
    print("All tests passed.")
