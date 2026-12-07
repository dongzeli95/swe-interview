"""
DoorDash / LeetCode 759: Employee Free Time

Each employee has a sorted list of non-overlapping working intervals
[start, end]. Return the finite intervals of positive length during which all
employees are free, in sorted order.

    schedule = [[[1, 2], [5, 6]], [[1, 3]], [[4, 10]]]  -> [[3, 4]]
    schedule = [[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]]  -> [[5, 6], [7, 9]]

Approaches:
1. Merge: flatten all intervals, sort by start, sweep while keeping the
   merged interval with the furthest end. Whenever the next interval starts
   after the current end, the gap is common free time.
   Time: O(N log N) for N total intervals, Space: O(N).
"""


def employee_free_time(schedule):
    """schedule: list (per employee) of [start, end] lists."""
    intervals = sorted((iv for emp in schedule for iv in emp), key=lambda iv: iv[0])
    res = []
    if not intervals:
        return res
    cur = intervals[0]
    for iv in intervals:
        if cur[1] < iv[0]:
            res.append([cur[1], iv[0]])
            cur = iv
        elif cur[1] < iv[1]:
            cur = iv
    return res


if __name__ == "__main__":
    assert employee_free_time([[[1, 2], [5, 6]], [[1, 3]], [[4, 10]]]) == [[3, 4]]
    assert employee_free_time([[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]]) == [[5, 6], [7, 9]]
    assert employee_free_time([[[1, 5]], [[2, 3]]]) == []
    assert employee_free_time([]) == []
    print("All tests passed.")
