"""
LeetCode 370: Range Addition
https://leetcode.com/problems/range-addition/

You are given an integer length and an array updates where
updates[i] = [startIdxi, endIdxi, inci]. You have an array arr of length
`length` with all zeros. In the ith operation, increment all the elements
arr[startIdxi], ..., arr[endIdxi] by inci. Return arr after applying all the
updates.

Ex1:
Input: length = 5, updates = [[1,3,2],[2,4,3],[0,2,-2]]
Output: [-2,0,3,5,3]

Ex2:
Input: length = 10, updates = [[2,4,6],[5,6,8],[1,9,-4]]
Output: [0,-4,2,2,2,4,4,-4,-4,-4]

Approaches:
    1. Brute force: apply every update directly. Time: O(M*N), Space: O(1).
    2. Difference array + prefix sum: mark range boundaries, then take the
       running sum. Time: O(L + M), Space: O(L).
"""

# Brute Force
# M updates, N
# Time: O(M*N)

# Update boundaries of update range so that we can leverage prefix sum
# to carry out the final output of the array.
# Time: O(L + M), Space: O(L)
def rangeAddition(length, updates):
    nums = [0 for _ in range(0, length)]
    for u in updates:
        val = u[2]
        nums[u[0]] += val

        if u[1]+1 < length:
            nums[u[1]+1] -= val

    sum = 0
    for i in range(0, length):
        sum += nums[i]
        nums[i] = sum

    return nums


if __name__ == "__main__":
    assert rangeAddition(5, [[1, 3, 2], [2, 4, 3], [0, 2, -2]]) == [-2, 0, 3, 5, 3]
    assert rangeAddition(10, [[2, 4, 6], [5, 6, 8], [1, 9, -4]]) == [0, -4, 2, 2, 2, 4, 4, -4, -4, -4]
    print("All tests passed.")
