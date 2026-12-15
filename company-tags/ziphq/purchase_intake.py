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
