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
