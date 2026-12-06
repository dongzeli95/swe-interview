// https://leetcode.com/problems/range-addition/

// You are given an integer length and an array updates where updates[i] = [startIdxi, endIdxi, inci].
// You have an array arr of length length with all zeros, and you have some operation to apply on arr. 
// In the ith operation, you should increment all the elements arr[startIdxi], arr[startIdxi + 1], ..., arr[endIdxi] by inci.
// Return arr after applying all the updates.

// Ex1:
// Input: length = 5, updates = [[1,3,2],[2,4,3],[0,2,-2]]
// Output: [-2,0,3,5,3]

// Ex2:
// Input: length = 10, updates = [[2,4,6],[5,6,8],[1,9,-4]]
// Output: [0,-4,2,2,2,4,4,-4,-4,-4]

// Brute Force
// M updates, N
// Time: O(M*N)

// Update boundaries of update range so that we can leverage prefix sum
// to carry out the final output of the array.
// Time: O(L + M), Space: O(L)

#include <vector>
#include <iostream>
#include <cassert>

using namespace std;

// Brute force: O(M*N). Boundary update + prefix sum below.
// Time: O(L + M), Space: O(L)
vector<int> rangeAddition(int length, vector<vector<int>>& updates) {
    vector<int> nums(length, 0);
    for (auto& u : updates) {
        nums[u[0]] += u[2];
        if (u[1] + 1 < length) {
            nums[u[1] + 1] -= u[2];
        }
    }

    int sum = 0;
    for (int i = 0; i < length; i++) {
        sum += nums[i];
        nums[i] = sum;
    }
    return nums;
}

int main() {
    vector<vector<int>> updates = {{1, 3, 2}, {2, 4, 3}, {0, 2, -2}};
    assert((rangeAddition(5, updates) == vector<int>{-2, 0, 3, 5, 3}));

    updates = {{2, 4, 6}, {5, 6, 8}, {1, 9, -4}};
    assert((rangeAddition(10, updates) == vector<int>{0, -4, 2, 2, 2, 4, 4, -4, -4, -4}));

    cout << "All tests passed!" << endl;
    return 0;
}
