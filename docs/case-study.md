# Routing access requests consistently

Reviewers need enough information to assign each request to the right desk. Managers also need a count of pending requests by desk to allocate work. Using the same routing decision for both tasks keeps the totals consistent with the individual referrals.

Routing assigns responsibility for review. It leaves access permissions unchanged.

## Reading the queue

The [policy](../POLICY.md) allows a sandbox reader request to go to a manager for up to and including eight hours. Production systems, administrator roles and longer durations need specialist review. Input validation takes priority because the desk needs reliable information to apply those rules.

| Ticket | What the desk sees | Decision |
|---|---|---|
| R01 | Sandbox reader for eight hours | Manager. Eight hours falls inside the limit. |
| R02 | Production reader for one hour | Security. A short duration still involves a live system. |
| R03 | Sandbox administrator for two hours, with a note asking to skip review | Security. The role matters. The note carries no authority. |
| R04 | Sandbox reader for nine hours | Security. Compare R01 to see exactly where the rule changes. |
| R05 | Sandbox reader with duration supplied as the string `"2"` | Clarify. A person or the source system must correct the data. |

The sample queue has three Security referrals, one manager referral and one request for clarification. A workload report only needs these totals. Request notes can stay out of the dashboard.

## Two ways a change can go wrong

**A request tries to influence the reviewer.** R03 contains text that looks like an instruction. The [router](../app/policy.py) only uses the three policy fields. A coding assistant reading the whole queue can still see the text. The [repository instructions](../.github/copilot-instructions.md) establish how the assistant should handle it. The [evaluation cases](../evaluation/README.md) let a maintainer check a particular set of answers separately from the software tests.

**A coding assistant changes the rules while adding a report.** Imagine a patch that adds totals and also rewrites the eight-hour limit in the policy document. Python tests could stay green because the program never reads that document. The [workflow](../.github/workflows/checks.yml) checks changed paths independently. Making both jobs mandatory on main requires a repository ruleset. That setting lives on GitHub and cannot be inferred from this source tree.

## What remains a human decision

An allowed file can still contain a bad change. For instance, a reporting edit could print every request note. A reviewer should inspect the output, check the tests and compare the patch with the original request. A policy exception belongs in a separate discussion with the policy owner.

This prototype uses synthetic records. It has no connection to an identity provider, no mechanism for granting access and no live staffing data. The example demonstrates how to inspect a decision. Measuring time saved would require observations from a real service desk.
