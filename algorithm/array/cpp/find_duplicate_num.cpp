// https://leetcode.com/problems/find-the-duplicate-number/

// Given an array of integers nums containing n + 1 integers where each integer is in the range [1, n] inclusive.
// There is only one repeated number in nums, return this repeated number.
// You must solve the problem without modifying the array nums and uses only constant extra space.

// Ex1:
// Input: nums = [1,3,4,2,2]
// Output: 2

// Ex2:
// Input: nums = [3,1,3,4,2]
// Output: 3


#include <vector>
#include <iostream>
#include <cassert>

using namespace std;

// Floyd's cycle detection. Time: O(n), Space: O(1)
int findDuplicate(vector<int>& nums) {
    // Phase 1
    int slow = nums[0];
    int fast = nums[0];
    while (true) {
        slow = nums[slow];
        fast = nums[nums[fast]];
        if (slow == fast) {
            break;
        }
    }

    // Phase 2
    slow = nums[0];
    while (slow != fast) {
        slow = nums[slow];
        fast = nums[fast];
    }
    return slow;
}

int main() {
    vector<int> nums = {1, 3, 4, 2, 2};
    assert(findDuplicate(nums) == 2);

    nums = {3, 1, 3, 4, 2};
    assert(findDuplicate(nums) == 3);

    cout << "All tests passed!" << endl;
    return 0;
}
