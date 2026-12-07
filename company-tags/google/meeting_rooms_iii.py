"""
Google / LeetCode 2402: Meeting Rooms III

There are n rooms numbered 0..n-1 and meetings[i] = [start, end) with unique
starts. Meetings are allocated in order of start time:
  - a meeting takes the unused room with the lowest number;
  - if none is free, it is delayed until a room frees up and keeps its original
    duration (earlier original start gets the freed room first).
Return the room that held the most meetings (lowest number on ties).

    n=2, [[0,10],[1,5],[2,7],[3,4]]            -> 0
    n=3, [[1,20],[2,10],[3,5],[4,9],[6,8]]     -> 1

Approaches:
1. Two heaps: a min-heap of free room numbers and a min-heap of busy rooms
   ordered by (end time, room). Before placing each meeting, release rooms
   whose end time <= start. Use the lowest free room, otherwise take the
   earliest-finishing busy room and push the meeting back by its duration.
   A separate free-room heap is required: using only the busy heap could
   pick a higher-numbered room that merely finished earlier.
   Time: O(m log m + m log n), Space: O(n).
"""
import heapq


def most_booked(n, meetings):
    if not meetings or n == 0:
        return 0

    meetings = sorted(meetings, key=lambda m: m[0])
    free = list(range(n))  # already a valid min-heap
    busy = []  # (end_time, room)
    held = {}

    for start, end in meetings:
        duration = end - start
        while busy and busy[0][0] <= start:
            _, room = heapq.heappop(busy)
            heapq.heappush(free, room)

        if free:
            room = heapq.heappop(free)
            new_end = end
        else:
            prev_end, room = heapq.heappop(busy)
            new_end = prev_end + duration

        held[room] = held.get(room, 0) + 1
        heapq.heappush(busy, (new_end, room))

    best_room, best_count = -1, 0
    for room, cnt in held.items():
        if cnt > best_count or (cnt == best_count and room < best_room):
            best_room, best_count = room, cnt
    return best_room


if __name__ == "__main__":
    assert most_booked(2, [[0, 10], [1, 5], [2, 7], [3, 4]]) == 0
    assert most_booked(3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]) == 1
    assert most_booked(3, [[0, 10], [1, 9], [2, 8], [3, 7], [4, 6]]) == 1
    # The lowest-numbered free room must win even if another room freed earlier.
    assert most_booked(4, [[18, 19], [3, 12], [17, 19], [2, 13], [7, 10]]) == 0
    print("All tests passed.")
