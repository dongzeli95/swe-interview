"""
Lyft: Job Scheduler

Each input line is `<jobId> <HHMM start> <minutes>`, e.g. `J1 0023 45` means job
J1 starts at 00:23 and runs 45 minutes. Machines are created on demand (M1,
M2, ...). Assign every job (processed in start-time order) to the idle machine
with the smallest number; if none is idle, add a new machine. A machine whose
previous job ends exactly at the new job's start counts as idle.

    J1 0023 45
    J2 0025 10
    J3 0100 60
    J4 0108 20
    J5 0201 30
    J6 0112 30
    ->  J1:M1, J2:M2, J3:M2, J4:M1, J5:M1, J6:M3

Open questions from the interview: duplicate jobs, overnight jobs (not handled;
times are minutes since midnight).

Approaches:
1. Sort jobs by start. Keep a min-heap of busy machines by (end time, id) and a
   min-heap of idle machine ids. Before each job, move machines whose end time
   <= job start to the idle heap, then take the smallest idle id (or create a
   new machine).
   Time: O(m log m + m log n), Space: O(n + m).
"""
import heapq


def parse_time(s):
    return int(s[:2]) * 60 + int(s[2:4])


class Job:
    def __init__(self, job_id, start_time, duration):
        self.job_id = job_id
        self.start = parse_time(start_time)
        self.end = self.start + int(duration)


def job_scheduler(jobs):
    """Return {job_id: 'M<k>'}."""
    if not jobs:
        return {}

    jobs = sorted(jobs, key=lambda j: j.start)
    occupied = []  # (end_time, machine_id)
    idle = [1]  # machine ids
    next_id = 2
    assignments = {}

    for job in jobs:
        while occupied and occupied[0][0] <= job.start:
            _, machine = heapq.heappop(occupied)
            heapq.heappush(idle, machine)

        if idle:
            machine = heapq.heappop(idle)
        else:
            machine = next_id
            next_id += 1
        heapq.heappush(occupied, (job.end, machine))
        assignments[job.job_id] = "M%d" % machine

    return assignments


def parse_stdin(lines):
    jobs = []
    for line in lines:
        parts = line.split()
        if len(parts) == 3:
            jobs.append(Job(*parts))
    return jobs


if __name__ == "__main__":
    lines = [
        "J1 0023 45",
        "J2 0025 10",
        "J3 0100 60",
        "J4 0108 20",
        "J5 0201 30",
        "J6 0112 30",
    ]
    res = job_scheduler(parse_stdin(lines))
    assert res == {"J1": "M1", "J2": "M2", "J3": "M2", "J4": "M1", "J5": "M1", "J6": "M3"}

    res = job_scheduler(parse_stdin(["J1 0023 45", "J2 0025 10", "J3 0100 60"]))
    assert res == {"J1": "M1", "J2": "M2", "J3": "M2"}

    assert job_scheduler([]) == {}
    print("All tests passed.")
