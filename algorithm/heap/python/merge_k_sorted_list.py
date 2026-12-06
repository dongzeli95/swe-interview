"""
LeetCode 23: Merge k Sorted Lists
https://leetcode.com/problems/merge-k-sorted-lists/

You are given an array of k linked-lists, each sorted in ascending order.
Merge all the linked-lists into one sorted linked-list and return it.

Ex1:
Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]

Ex2:
Input: lists = []
Output: []

Approaches:
    1. mergeKLists: min-heap over list heads. Time: O(N log k), Space: O(k).
"""
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, v: int):
        self.val = v
        self.next: Optional["ListNode"] = None


# Time: O(N log k), Space: O(k)
def mergeKLists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None

    head = ListNode(-1)
    cursor = head

    # Python's heapq is a min-heap; use (val, tiebreaker, node) since ListNode
    # itself isn't comparable when vals tie.
    pq: List = []
    counter = 0
    for node in lists:
        if node is None:
            continue
        heapq.heappush(pq, (node.val, counter, node))
        counter += 1

    while pq:
        _, _, curr = heapq.heappop(pq)

        # print(curr.val)

        if curr.next is not None:
            heapq.heappush(pq, (curr.next.val, counter, curr.next))
            counter += 1

        curr.next = None
        cursor.next = curr
        cursor = cursor.next

    return head.next


def _build(vals):
    head = ListNode(-1)
    cur = head
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return head.next


def _to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    lists = [_build([1, 4, 5]), _build([1, 3, 4]), _build([2, 6])]
    assert _to_list(mergeKLists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert mergeKLists([]) is None
    assert mergeKLists([None]) is None
    print("All tests passed.")
