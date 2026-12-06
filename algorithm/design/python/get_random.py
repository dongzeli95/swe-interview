"""
LeetCode 380: Insert Delete GetRandom O(1)
https://leetcode.com/problems/insert-delete-getrandom-o1/

Implement the RandomizedSet class:
    RandomizedSet() Initializes the RandomizedSet object.
    bool insert(int val) Inserts an item val into the set if not present.
        Returns true if the item was not present, false otherwise.
    bool remove(int val) Removes an item val from the set if present.
        Returns true if the item was present, false otherwise.
    int getRandom() Returns a random element from the current set of elements
        (at least one element exists when called). Each element must have the
        same probability of being returned.
Each function must work in average O(1) time complexity.

Ex1:
Input: ["RandomizedSet","insert","remove","insert","getRandom","remove","insert","getRandom"]
       [[],[1],[2],[2],[],[1],[2],[]]
Output: [null,true,false,true,2,true,false,2]  (first getRandom is 1 or 2)

Approaches:
    1. Array + hashmap(value -> index): insert appends; remove swaps the target
       with the last element and pops; getRandom picks a random index.
       Time: O(1) average, Space: O(n).
       Note: unlike the LRU cache we only insert and remove at one end of the
       array, so the hashmap index update is O(1).
"""

import random

# Time: O(1), Space: O(n)
class RandomizedSet:
    def __init__(self):
        self.arr = []
        self.m = {}

    def insert(self, val: int) -> bool:
        if val in self.m:
            return False
        self.arr.append(val)
        idx = len(self.arr)-1
        self.m[val] = idx
        return True

    def remove(self, val: int) -> bool:
        if val not in self.m:
            return False
        
        idx = self.m[val]
        lastIdx = len(self.arr)-1
        self.m[self.arr[lastIdx]] = idx
        self.arr[idx], self.arr[lastIdx] = self.arr[lastIdx], self.arr[idx]
        self.arr.pop()
        del self.m[val]
        return True

    def getRandom(self) -> int:
        random_index = random.randint(0, len(self.arr) - 1)
        return self.arr[random_index]

def main():
    randomized_set = RandomizedSet()
    
    # Test insert operation
    assert randomized_set.insert(1) == True
    
    # Test remove operation when element is not present
    assert randomized_set.remove(2) == False
    
    # Test insert operation
    assert randomized_set.insert(2) == True
    
    # Can't assert getRandom because it's random
    _ = randomized_set.getRandom()
    
    # Test remove operation
    assert randomized_set.remove(1) == True
    
    # Test insert operation when element is already present
    assert randomized_set.insert(2) == False
    
    # Can't assert getRandom because it's random
    _ = randomized_set.getRandom()
    
    print("All tests passed.")

if __name__ == "__main__":
    main()
