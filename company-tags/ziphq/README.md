# Zip (ziphq) — Interview Prep

Zip is a procurement / intake-to-pay platform, so the practical coding round is flavored around purchase requests, fraud/risk alerts and approval rules.

## Problems

| Problem | Parts | Files |
|---|---|---|
| **Purchase Request Intake** | Part 1: sliding warning windows. Part 2: replay under a changed alert level | [`purchase_intake.md`](./purchase_intake.md), [`purchase_intake.py`](./purchase_intake.py), [`purchase_intake_test.py`](./purchase_intake_test.py) |

Run tests: `cd company-tags/ziphq && python purchase_intake_test.py`

## Interview strategy

- **Finish and test Part 1 first.** Add `_history` / `_decisions` only when Part 2 starts, so it doesn't look like you over-built Part 1.
- Say the prefix-sum idea out loud early: it makes each window check O(1) and makes the replay trivial.
- Share one `_is_approved(prefix)` between live and replay so the rule can't drift.
