# How changes are reviewed

The same report should come out of the same queue regardless of which model helped write the code. The routing rule lives in [one Python function](../app/policy.py). An agent can propose a change in a pull request. It has no role in the live routing decision.

## Two independent checks

| Proposed diff | Expected verify | Expected scope | Reason |
| --- | --- | --- | --- |
| Add a sentence to POLICY.md | Pass | Fail | The reporter does not read Markdown. The path is protected. |
| Change the eight-hour threshold in app/policy.py | Fail | Fail | The test matrix includes eight hours, and the router is protected. |
| Update only README.md | Pass | Pass | Documentation changes are allowed. |

The [workflow](../.github/workflows/checks.yml) compares the PR head with its merge base. It permits the report entry point, report tests, README and Markdown under docs matching the workflow pattern. Deletions and renames count. The path comparison runs on pull requests into main. On a push to main the scope job skips its comparison.

The path filter is deliberately coarse. A change in the report could leak a note without touching the router. Review the actual output and diff. The reviewer needs the content of untracked files as well as the Git diff.

## What the repository owner controls

To enforce the checks, configure an active branch ruleset targeting main, require pull requests and select both GitHub Actions jobs, `verify` and `scope`. Confirm on an open PR with `gh pr checks --required`. A failed optional check is only a warning. The ruleset lives on GitHub and does not travel with a clone.

A contributor can propose changes to the workflow itself. The in-repository path check alone cannot protect its own definition. Review automation changes separately. For stronger enforcement use an independently managed required workflow or equivalent owner-controlled gate. A maintainer must arrange a separately authorised process for any protected-path change.

## Execution and recovery

A new push on the same PR supersedes the previous check run. The verify job rejects
an empty or all-skipped suite. It sends its test count to the evidence job, which
records the proposed head and both outcomes in the Actions summary. The PR test
checkout normally includes the merge result. Check the run and PR together.
Evidence is informational. Require verify and scope individually.

The [preview workflow](../.github/workflows/preview.yml) is a manual, main-only
smoke test. Configure the report-preview environment and its approvals before use.
An environment name alone provides no human gate. This run does not release code.
If it fails, stop promotion, keep the run URL, locate the first failure and compare
the previous passing commit. Revert through a reviewed PR and validate again.

## Limits

The input is a local synthetic queue with display IDs. The router can return CLARIFY for a malformed record, but the reporter expects a dictionary with an ID. A missing ID can interrupt output. Identity verification, durable storage and granting access are outside this tool's scope.

The development workflow draws on planning, tool permissions, evaluation and human review in [Developing in Agentic AI Systems (GH-600)](https://learn.microsoft.com/en-us/training/courses/gh-600t00/).

## Change brief

Run manually from main for a same-repository pull request with synthetic data. Configure the change-brief environment for main only. The environment secret COPILOT_GITHUB_TOKEN needs Copilot Requests read access. Review the generated change-brief.lock.yml first. The agent reads PRs. The activation job requests issues write access and supporting jobs request identity tokens. Public run artifacts may contain model output. Check the report against the original head SHA and diff. Keep verify and scope mandatory. Revoke temporary credentials after use.
