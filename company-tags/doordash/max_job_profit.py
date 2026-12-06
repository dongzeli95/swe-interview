"""
DoorDash: Maximum Profit in Job Scheduling / Dasher Delivery Schedule

Part 1 (LeetCode 1235): jobs i run on [startTime[i], endTime[i]) and pay
profit[i]. Choose non-overlapping jobs (a job may start exactly when another
ends) to maximise total profit.

    start=[1,2,3,3], end=[3,4,5,6], profit=[50,10,40,70]      -> 120
    start=[1,2,3,4,6], end=[3,5,10,6,9], profit=[20,20,100,70,60] -> 150
    start=[1,1,1], end=[2,3,4], profit=[5,6,4]                -> 6

Part 2 (Dasher): only deliveries lying fully inside [start_time, end_time] may
be taken; a dasher does one delivery at a time.

    start_time=0, end_time=10
    d_starts=[2,3,5,7], d_ends=[6,5,11,10], d_pays=[5,2,4,1] -> 6

Follow up 1: also return which deliveries were selected (indices).
Follow up 2: allow up to k deliveries at the same time. (The C++ draft of this
part indexes an unsorted array and crashes; here it is solved with a
min-cost max-flow over the compressed timeline.)

Approaches:
1. Sort by end time; dp maps end time -> best profit finishing by that time.
   For each job, binary search the best profit among end times <= start.
   Time: O(n log n), Space: O(n).
2. Follow up 1: also store the previous end time and chosen delivery in each
   dp entry, then walk back from the last entry.
   Time: O(n log n), Space: O(n).
3. Follow up 2: timeline nodes joined by capacity-k zero-cost edges; each
   delivery is a capacity-1 edge with cost -pay. Pushing k units of flow with
   successive shortest paths selects the best k-colourable set of deliveries.
   Time: O(k * V * E) with Bellman-Ford, Space: O(V + E).
"""
import bisect


class _SortedMap:
    """Tiny ordered map: sorted keys + dict, enough for upper_bound/prev/rbegin."""

    def __init__(self, first_key, first_val):
        self.keys = [first_key]
        self.vals = {first_key: first_val}

    def prev_of_upper_bound(self, key):
        """Entry with the largest key <= key (the C++ prev(upper_bound(key)))."""
        idx = bisect.bisect_right(self.keys, key) - 1
        return self.keys[idx], self.vals[self.keys[idx]]

    def last(self):
        return self.keys[-1], self.vals[self.keys[-1]]

    def __contains__(self, key):
        return key in self.vals

    def __getitem__(self, key):
        return self.vals[key]

    def __setitem__(self, key, val):
        if key not in self.vals:
            bisect.insort(self.keys, key)
        self.vals[key] = val


def job_scheduling(start_time, end_time, profit):
    """LeetCode 1235 maximum profit with non-overlapping jobs."""
    jobs = sorted(zip(end_time, start_time, profit))
    dp = _SortedMap(0, 0)
    for end, start, pay in jobs:
        cur = dp.prev_of_upper_bound(start)[1] + pay
        if cur > dp.last()[1]:
            dp[end] = cur
    return dp.last()[1]


def _eligible(start_time, end_time, d_starts, d_ends, d_pays):
    return sorted(
        (e, s, p, i)
        for i, (s, e, p) in enumerate(zip(d_starts, d_ends, d_pays))
        if s >= start_time and e <= end_time
    )


def max_delivery_profit(start_time, end_time, d_starts, d_ends, d_pays):
    deliveries = _eligible(start_time, end_time, d_starts, d_ends, d_pays)
    dp = _SortedMap(0, 0)
    for end, start, pay, _ in deliveries:
        cur = dp.prev_of_upper_bound(start)[1] + pay
        if cur > dp.last()[1]:
            dp[end] = cur
    return dp.last()[1]


def max_delivery_profit_with_jobs(start_time, end_time, d_starts, d_ends, d_pays):
    """Follow up 1: indices of the deliveries in one optimal schedule."""
    deliveries = _eligible(start_time, end_time, d_starts, d_ends, d_pays)
    # end time -> (profit, previous end time, delivery index)
    dp = _SortedMap(0, (0, -1, -1))
    for end, start, pay, idx in deliveries:
        prev_end, (prev_profit, _, _) = dp.prev_of_upper_bound(start)
        cur = prev_profit + pay
        if end not in dp or cur > dp[end][0]:
            dp[end] = (cur, prev_end, idx)

    selected = []
    last_end = dp.last()[0]
    while last_end != 0:
        _, prev_end, idx = dp[last_end]
        selected.append(idx)
        last_end = prev_end
    selected.reverse()
    return selected


def max_delivery_profit_parallel(start_time, end_time, d_starts, d_ends, d_pays, max_parallel):
    """Follow up 2: at most max_parallel deliveries may overlap at any moment."""
    chosen = [
        (s, e, p)
        for s, e, p in zip(d_starts, d_ends, d_pays)
        if s >= start_time and e <= end_time
    ]
    base = sum(p for s, e, p in chosen if s == e)  # empty intervals never overlap
    jobs = [(s, e, p) for s, e, p in chosen if s < e]
    if not jobs or max_parallel <= 0:
        return base

    times = sorted({t for s, e, _ in jobs for t in (s, e)})
    index = {t: i for i, t in enumerate(times)}
    n = len(times)

    graph = [[] for _ in range(n)]  # edge: [to, cap, cost, rev_index]

    def add_edge(u, v, cap, cost):
        graph[u].append([v, cap, cost, len(graph[v])])
        graph[v].append([u, 0, -cost, len(graph[u]) - 1])

    for i in range(n - 1):
        add_edge(i, i + 1, max_parallel, 0)
    for s, e, p in jobs:
        add_edge(index[s], index[e], 1, -p)

    profit = 0
    flow = 0
    src, dst = 0, n - 1
    while flow < max_parallel:
        dist = [float("inf")] * n
        dist[src] = 0
        parent = [None] * n  # (node, edge index)
        changed = True
        while changed:  # Bellman-Ford (negative costs, no negative cycles)
            changed = False
            for u in range(n):
                if dist[u] == float("inf"):
                    continue
                for ei, (v, cap, cost, _) in enumerate(graph[u]):
                    if cap > 0 and dist[u] + cost < dist[v]:
                        dist[v] = dist[u] + cost
                        parent[v] = (u, ei)
                        changed = True
        if dist[dst] >= 0:  # no further profitable augmentation
            break
        push = max_parallel - flow
        v = dst
        while v != src:
            u, ei = parent[v]
            push = min(push, graph[u][ei][1])
            v = u
        v = dst
        while v != src:
            u, ei = parent[v]
            graph[u][ei][1] -= push
            graph[v][graph[u][ei][3]][1] += push
            v = u
        flow += push
        profit += -dist[dst] * push
    return base + profit


if __name__ == "__main__":
    assert job_scheduling([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120
    assert job_scheduling([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150
    assert job_scheduling([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6

    d_starts, d_ends, d_pays = [2, 3, 5, 7], [6, 5, 11, 10], [5, 2, 4, 1]
    assert max_delivery_profit(0, 10, d_starts, d_ends, d_pays) == 6
    assert max_delivery_profit(0, 11, d_starts, d_ends, d_pays) == 6

    assert max_delivery_profit_with_jobs(0, 10, d_starts, d_ends, d_pays) == [0, 3]
    assert max_delivery_profit_with_jobs(0, 11, d_starts, d_ends, d_pays) == [1, 2]
    assert max_delivery_profit_with_jobs(4, 10, d_starts, d_ends, d_pays) == [3]

    assert max_delivery_profit_parallel(0, 10, d_starts, d_ends, d_pays, 1) == 6
    assert max_delivery_profit_parallel(0, 10, d_starts, d_ends, d_pays, 2) == 8
    assert max_delivery_profit_parallel(0, 11, d_starts, d_ends, d_pays, 1) == 6
    assert max_delivery_profit_parallel(0, 11, d_starts, d_ends, d_pays, 2) == 12

    print("All tests passed.")
