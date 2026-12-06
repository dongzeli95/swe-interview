"""
Meeting Scheduler

Design a meeting scheduler that books time slots for incoming meetings. A meeting
occupies one or more consecutive time slots and never overlaps another meeting.
Initially there are 8 available slots (0..7). The scheduler supports:
  (A) schedule(D): book D consecutive available slots (D in 1..8), or reject
      the meeting if there are no such slots.
  (B) cancel(id): free all slots booked for a previously scheduled meeting.

Ex1:
Input: schedule(2), schedule(1), cancel(first meeting), schedule(3), schedule(4)
Output: "0#2", "2#1", True, "3#3", "REJECT"

Approaches:
    1. Scheduler: linear scan over a boolean slot array.
       - schedule(D): O(N * D) worst case scan for a free window.
       - cancel(id): O(D) to free the booked slots.
       - Space: O(N) for the slot array.
"""

from typing import Tuple


class Scheduler:
    def __init__(self, s: int) -> None:
        self.size = s
        self.slots = [True] * s  # True == idle/free

    def is_room_idle(self, start: int, duration: int) -> bool:
        for i in range(start, start + duration):
            if not self.slots[i]:
                return False
        return True

    def schedule(self, duration: int) -> str:
        for i in range(self.size):
            if i + duration > self.size:
                break
            if self.is_room_idle(i, duration):
                # mark slots as busy
                for pos in range(i, i + duration):
                    self.slots[pos] = False
                return f"{i}#{duration}"
        return "REJECT"

    def decodeID(self, meeting_id: str) -> Tuple[int, int]:
        pos = meeting_id.find('#')
        start = meeting_id[:pos]
        dur = meeting_id[pos + 1:]
        return int(start), int(dur)

    def cancel(self, meeting_id: str) -> bool:
        start, dur = self.decodeID(meeting_id)
        for i in range(start, start + dur):
            self.slots[i] = True
        return True

    def debug(self) -> None:
        print(" ".join("1" if x else "0" for x in self.slots))


if __name__ == "__main__":
    s = Scheduler(8)
    meeting2 = s.schedule(2)
    assert meeting2 == "0#2"
    assert s.schedule(1) == "2#1"
    assert s.cancel(meeting2) is True
    assert s.slots == [True, True, False, True, True, True, True, True]
    assert s.schedule(3) == "3#3"
    assert s.schedule(4) == "REJECT"
    assert s.schedule(2) == "0#2"
    assert s.schedule(2) == "6#2"
    assert s.schedule(1) == "REJECT"
    print("All tests passed.")
