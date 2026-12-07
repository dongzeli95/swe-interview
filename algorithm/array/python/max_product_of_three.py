"""
LeetCode 628: Maximum Product of Three Numbers
https://leetcode.com/problems/maximum-product-of-three-numbers/

Given an integer array nums, find three numbers whose product is maximum and
return the maximum product.

Ex1:
Input: nums = [1,2,3]
Output: 6

Ex2:
Input: nums = [1,2,3,4]
Output: 24

Ex3:
Input: nums = [-1,-2,-3]
Output: -6

Approaches:
    1. Sort: max of (two smallest * largest) and (three largest).
       Time: O(n log n), Space: O(1).
    2. Single pass tracking two minimums and three maximums.
       Time: O(n), Space: O(1).
"""

def maximumProduct(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    # 1. Sort the array
    # 2. Get the max of the product of the first 3 elements and the product of the last 3 elements
    # 3. Get the max of the product of the first 2 elements and the last element
    # 4. Get the max of the product of the last 2 elements and the first element
    # 5. Return the max of 2, 3, 4
    nums.sort()
    return max(nums[0] * nums[1] * nums[-1], nums[-1] * nums[-2] * nums[-3])

def maximumProduct2(nums):
    if len(nums) == 0:
        return 0

    mn = min(nums)
    mx = max(nums)
    min1 = mx
    min2 = mx
    max1 = mn
    max2 = mn
    max3 = mn

    for val in nums:
        if val < min1:
            min2 = min1
            min1 = val
        elif val < min2:
            min2 = val

        if val > max1:
            max3 = max2
            max2 = max1
            max1 = val
        elif val > max2:
            max3 = max2
            max2 = val
        elif val > max3:
            max3 = val

    # print("min1: "+ str(min1) + " min2: " + str(min2) + " max1: " + str(max1) + " max2: " + str(max2) + " max3: " + str(max3))
    return max(min1*min2*max1, max1*max2*max3)



if __name__ == "__main__":
    assert maximumProduct([1, 2, 3]) == 6
    assert maximumProduct2([1, 2, 3]) == 6
    assert maximumProduct([1, 2, 3, 4]) == 24
    assert maximumProduct2([1, 2, 3, 4]) == 24
    assert maximumProduct([-1, -2, -3]) == -6
    assert maximumProduct2([-1, -2, -3]) == -6
    assert maximumProduct([1, -2, -3, -2]) == 6
    assert maximumProduct2([1, -2, -3, -2]) == 6
    print("All tests passed.")
