# Purchase Request Intake (Zip)

## Part 1 · Live decisions

You inherited a procurement service that records every request and always approves it. Extend `PurchaseIntake` to enforce configurable warning windows `(N, limit)`.

- A request contributes **one** warning if **any** of its alerts has level `warning`.
- Before deciding the current request, count warnings among up to the previous `N` submissions, **including rejected** requests.
- Reject if **any** window exceeds its limit. Equality is allowed. No windows → approve everything.
- Window `(3, 1)`, flags `T, T, F, T, F` → `approve, approve, reject, reject, reject`.
- Keep the existing API. Up to 100,000 requests and 10 windows.

## Part 2 · Replay after an alert-level change

```python
def replay(self, rule_id: str, new_level: AlertLevel) -> Tuple[int, int]: ...
```

Re-evaluate the recorded requests in order under the same windows, treating every alert whose rule ID matches `rule_id` as `new_level` (`info` / `warning`). Other alerts keep their recorded level. Return `(changed_count, approved_amount_diff_cents)` = number of changed decisions and (replayed approved total − original approved total), which can be negative. Replay is a preview: it must not alter alerts, decisions or future live submissions, and is repeatable. Unknown rule → `(0, 0)`.

Example: `(3, 1)`, amounts 100–500, requests 1, 2, 4 each have a single `vendor` warning. `replay("vendor", "info")` → `(3, 1200)`.

Also explain: what happens if a request has a warning from a different rule, and how you verified live state is intact.

## Approach

Keep a **prefix sum** of warning flags: `prefix[i]` = warnings among the first `i` requests. For the next request (`n` earlier ones), warnings in the last `N` are

```
prefix[n] - prefix[max(0, n - N)]
```

So every window check is O(1). `max(0, ...)` handles `N > n`.

```python
def _is_approved(self, prefix):                  # shared by live + replay
    previous = len(prefix) - 1
    for size, limit in self._windows:
        if prefix[-1] - prefix[max(0, previous - size)] > limit:
            return False
    return True

def submit(self, request):
    decision = Decision(request.request_id, self._is_approved(self._warnings))
    self._warnings.append(self._warnings[-1] + self._is_warning(request))
    self._history.append(request)      # Part 2 only
    self._decisions.append(decision)   # Part 2 only
    return decision

def replay(self, rule_id, new_level):
    prefix, changed, diff = [0], 0, 0  # fresh prefix: live state untouched
    for request, original in zip(self._history, self._decisions):
        approved = self._is_approved(prefix)
        if approved != original.approved:
            changed += 1
            diff += request.amount_cents if approved else -request.amount_cents
        prefix.append(prefix[-1] + self._is_warning(request, rule_id, new_level))
    return changed, diff
```

`_is_warning(request, rule_id=None, new_level=None)` is the single definition of "what counts as a warning", with an optional override used only by replay.

Full code: [`purchase_intake.py`](./purchase_intake.py).

## Complexity

n = requests, W = windows (≤ 10), A = total alerts.

| Operation | Time | Space |
|---|---|---|
| `submit` | O(W + alerts in request) | O(1) extra (one append to each list) |
| `replay` | O(n·W + A) | O(n) temporary prefix |
| Overall state | | O(n + A) for prefix, history, decisions |

At 100k requests × 10 windows, replay is ~1M cheap operations.

Why not a deque per window? It needs O(W) deques, eviction logic, and can't be reused for replay without rebuilding. The prefix array is one structure and shares the decision rule with replay.

## Follow-up answers

**A request also has a warning from a different rule?** Its flag is "any alert is a warning", evaluated *after* the override. Downgrading `vendor` to `info` doesn't clear the request's flag if a `geo` warning remains, so it still counts as one warning toward later windows. Likewise, multiple warnings on one request still count once, and upgrading a rule to `warning` on a request that already had another warning adds nothing. (Test: `test_other_rule_warning_keeps_flag`.)

**How I verified replay leaves live state intact:**
1. Snapshot `_warnings`, `_history`, `_decisions`, run `replay` twice, assert same result and unchanged snapshots (`test_replay_is_idempotent_and_preserves_live_state`).
2. Two identical intakes, replay on one, submit the same new request to both, assert equal decisions (`test_live_submission_after_replay_unaffected`).
3. Replay builds its own `prefix` and never writes to `self`; alerts are frozen dataclasses so overrides can't mutate them.

## Edge cases / pitfalls

- Counting only approved requests in the window (spec says rejected count too).
- Counting the current request's own warning in its own decision.
- Off-by-one in the window start (`max(0, n - N)`).
- Replay comparing to a recomputed "original" instead of the recorded decision.
- Dropping the whole flag when one rule is downgraded (other warnings may remain).
