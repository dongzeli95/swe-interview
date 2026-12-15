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

`_is_warning(request, rule_id=None, new_level=None)` is the single definition of "what counts as a warning", with an optional override used only by replay. `_is_approved(prefix)` is shared by live and replay so the rule can't drift.

## Solution

```python
"""
Zip (ziphq): Purchase request intake with warning windows + replay.

Part 1 (live): PurchaseIntake enforces configurable windows (N, limit).
    A request contributes ONE warning if any of its alerts has level "warning".
    Before deciding the current request, count warnings among up to the
    previous N submissions (rejected ones included). Reject if ANY window is
    over its limit (equality allowed). No windows -> approve everything.

Part 2 (replay): replay(rule_id, new_level) re-evaluates the recorded history
    as if every alert with that rule_id had new_level. Returns
    (changed_decisions, replayed_approved_total - original_approved_total).
    Pure preview: live state is never touched.

Key idea: keep a PREFIX SUM of warning flags, prefix[i] = warnings among the
first i requests. Warnings in the last N requests = prefix[n] - prefix[max(0, n-N)],
so each window check is O(1) and no per-request deque/eviction is needed.
The same `_is_approved(prefix)` is used by live submit AND replay (replay just
builds a fresh prefix), so the two can never disagree on the rule.

Complexity (n = requests, W = windows <= 10):
    submit : O(W) time, O(1) extra space (one append)
    replay : O(n * W + total alerts) time, O(n) space for the temp prefix
    total  : O(n) space for prefix + history + decisions

Assumptions to CLARIFY:
    - Window size N counts submissions, not time; N > n just means "all so far".
    - A request's own warning is NOT counted in its own decision.
    - Replay compares against the decision recorded at the time (original).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Sequence, Tuple

AlertLevel = str  # "info" | "warning"


@dataclass(frozen=True)
class Alert:
    rule_id: str
    level: AlertLevel


@dataclass(frozen=True)
class PurchaseRequest:
    request_id: str
    amount_cents: int
    alerts: Sequence[Alert] = field(default_factory=tuple)


@dataclass(frozen=True)
class Decision:
    request_id: str
    approved: bool


class PurchaseIntake:
    def __init__(self, windows: Sequence[Tuple[int, int]] = ()):
        self._windows = tuple(windows)
        self._warnings: List[int] = [0]  # prefix sums of warning flags
        # --- Part 2 only ---
        self._history: List[PurchaseRequest] = []
        self._decisions: List[Decision] = []

    # ---- shared by Part 1 and Part 2 ----
    def _is_approved(self, prefix: List[int]) -> bool:
        """Decide the NEXT request given prefix sums of all earlier requests."""
        previous = len(prefix) - 1  # number of earlier requests
        for size, limit in self._windows:
            warnings_in_window = prefix[-1] - prefix[max(0, previous - size)]
            if warnings_in_window > limit:
                return False  # this window is over its limit
        return True

    @staticmethod
    def _is_warning(
        request: PurchaseRequest,
        rule_id: Optional[str] = None,
        new_level: Optional[AlertLevel] = None,
    ) -> bool:
        """One warning if ANY alert is a warning (after optional override)."""
        return any(
            (new_level if a.rule_id == rule_id else a.level) == "warning"
            for a in request.alerts
        )

    # ---- Part 1 ----
    def submit(self, request: PurchaseRequest) -> Decision:
        decision = Decision(request.request_id, self._is_approved(self._warnings))
        self._warnings.append(self._warnings[-1] + self._is_warning(request))
        self._history.append(request)
        self._decisions.append(decision)
        return decision

    # ---- Part 2 ----
    def replay(self, rule_id: str, new_level: AlertLevel) -> Tuple[int, int]:
        prefix = [0]  # fresh prefix; live state untouched
        changed = 0
        amount_diff = 0
        for request, original in zip(self._history, self._decisions):
            approved = self._is_approved(prefix)
            if approved != original.approved:
                changed += 1
                amount_diff += request.amount_cents if approved else -request.amount_cents
            prefix.append(prefix[-1] + self._is_warning(request, rule_id, new_level))
        return changed, amount_diff
```

## Tests

Run with `python -m unittest` (save the solution as `purchase_intake.py` next to the tests).

```python
"""
Tests for purchase_intake.py.

Run: python purchase_intake_test.py
"""

import unittest

from purchase_intake import Alert, PurchaseIntake, PurchaseRequest


def req(i, warn=False, amount=100, alerts=None):
    if alerts is None:
        alerts = [Alert("vendor", "warning")] if warn else []
    return PurchaseRequest(f"r{i}", amount, alerts)


def run(intake, flags):
    return [intake.submit(req(i, f)).approved for i, f in enumerate(flags)]


class TestLive(unittest.TestCase):
    def test_no_windows_approves_all(self):
        self.assertEqual(run(PurchaseIntake(), [True] * 5), [True] * 5)

    def test_spec_example(self):
        self.assertEqual(
            run(PurchaseIntake([(3, 1)]), [True, True, False, True, False]),
            [True, True, False, False, False],
        )

    def test_equality_allowed(self):
        # limit 2: two prior warnings is fine, a third is not
        self.assertEqual(run(PurchaseIntake([(5, 2)]), [True, True, False, False]),
                         [True, True, True, True])

    def test_own_warning_not_counted(self):
        # first request has a warning but is decided on an empty window
        self.assertTrue(PurchaseIntake([(3, 0)]).submit(req(0, True)).approved)

    def test_window_slides_and_recovers(self):
        # (2,0): a warning blocks the next 2 requests, then it ages out
        self.assertEqual(run(PurchaseIntake([(2, 0)]), [True, False, False, False]),
                         [True, False, False, True])

    def test_rejected_requests_still_count(self):
        # r2 is rejected but carries a warning; it must keep the window hot
        self.assertEqual(run(PurchaseIntake([(1, 0)]), [True, True, False, False]),
                         [True, False, False, True])

    def test_window_larger_than_history(self):
        self.assertEqual(run(PurchaseIntake([(100, 1)]), [True, True, True]),
                         [True, True, False])

    def test_any_window_rejects(self):
        # (1,0) is tighter on recency, (10,2) on volume
        intake = PurchaseIntake([(1, 0), (10, 2)])
        # r1,r3,r5 rejected by the recency window; r6 by the volume window (3 > 2)
        self.assertEqual(run(intake, [True, False, True, False, True, False, False]),
                         [True, False, True, False, True, False, False])

    def test_multiple_alerts_count_once(self):
        r = req(0, alerts=[Alert("a", "warning"), Alert("b", "warning")])
        intake = PurchaseIntake([(3, 1)])
        intake.submit(r)
        self.assertTrue(intake.submit(req(1)).approved)  # 1 warning, not 2

    def test_info_only_is_not_a_warning(self):
        intake = PurchaseIntake([(3, 0)])
        intake.submit(req(0, alerts=[Alert("a", "info")]))
        self.assertTrue(intake.submit(req(1)).approved)

    def test_large_input(self):
        intake = PurchaseIntake([(i * 1000 + 1, i) for i in range(10)])
        for i in range(100_000):
            intake.submit(req(i, i % 3 == 0))
        self.assertEqual(len(intake._warnings), 100_001)


def spec_intake():
    intake = PurchaseIntake([(3, 1)])
    for i, (amt, warn) in enumerate(
        [(100, True), (200, True), (300, False), (400, True), (500, False)]
    ):
        intake.submit(req(i, warn, amt))
    return intake


class TestReplay(unittest.TestCase):
    def test_spec_example(self):
        self.assertEqual(spec_intake().replay("vendor", "info"), (3, 1200))

    def test_unknown_rule_is_noop(self):
        self.assertEqual(spec_intake().replay("nope", "info"), (0, 0))
        self.assertEqual(spec_intake().replay("nope", "warning"), (0, 0))

    def test_same_level_is_noop(self):
        self.assertEqual(spec_intake().replay("vendor", "warning"), (0, 0))

    def test_other_rule_warning_keeps_flag(self):
        # r1 also has a "geo" warning, so downgrading "vendor" can't clear it
        intake = PurchaseIntake([(3, 1)])
        data = [
            (100, [Alert("vendor", "warning"), Alert("geo", "warning")]),
            (200, [Alert("vendor", "warning")]),
            (300, []),
            (400, [Alert("vendor", "warning")]),
            (500, []),
        ]
        for i, (amt, alerts) in enumerate(data):
            intake.submit(req(i, amount=amt, alerts=alerts))
        # original: A A R R R ; replay flags: 1 0 0 0 0 -> all approved
        # r3 and r4 and r5 flip -> 3 changes, +300+400+500
        self.assertEqual(intake.replay("vendor", "info"), (3, 1200))
        # Same history, but r1's flag survives -> r2's window still sees 1 warning
        # (limit 1 allows it), unlike a naive "drop the request's flag" impl.

    def test_negative_diff_when_upgrading(self):
        intake = PurchaseIntake([(3, 0)])
        for i in range(4):
            intake.submit(req(i, amount=100, alerts=[Alert("vendor", "info")]))
        # all approved originally; as warnings: A R R R
        self.assertEqual(intake.replay("vendor", "warning"), (3, -300))

    def test_replay_is_idempotent_and_preserves_live_state(self):
        intake = spec_intake()
        before = (list(intake._warnings), list(intake._history), list(intake._decisions))
        first = intake.replay("vendor", "info")
        self.assertEqual(intake.replay("vendor", "info"), first)
        self.assertEqual(
            (intake._warnings, intake._history, intake._decisions), before
        )
        # alerts themselves unchanged (frozen dataclass, but check anyway)
        self.assertEqual(intake._history[0].alerts[0].level, "warning")

    def test_live_submission_after_replay_unaffected(self):
        a, b = spec_intake(), spec_intake()
        a.replay("vendor", "info")
        self.assertEqual(a.submit(req(9, True)), b.submit(req(9, True)))

    def test_empty_history(self):
        self.assertEqual(PurchaseIntake([(3, 1)]).replay("vendor", "info"), (0, 0))


if __name__ == "__main__":
    unittest.main()
```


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
