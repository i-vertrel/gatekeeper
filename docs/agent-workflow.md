# Who can change what

A change starts with an issue. The person responsible for the change specifies a result and which files can move. More than one agent may help, but each has a different job.

![How responsibility changes from reading to publishing a proposal](agent-authority.svg)

## Before the code changes

The [planner](../.github/agents/planner.agent.md) can read and search. The issue owner checks its proposed scope and examples before allowing edits. A local coding agent can then change the working copy. The developer decides what to stage and push.

## Reviewing one revision

The [general reviewer](../.github/agents/reviewer.agent.md) checks the request. The [privacy reviewer](../.github/agents/privacy.agent.md) follows the note through the report. The [test reviewer](../.github/agents/coverage.agent.md) checks whether a wrong result could still pass. Compare their findings on the same files. A new push can invalidate a review.

For dashboard work, the [export reviewer](../.github/agents/export.agent.md) also checks the keys and types. A boolean can compare equal to an integer in Python. A correct-looking total can therefore hide a broken interface. Record the two profiles, revision, decision and fallback before changing the assignment.

## Delegating publication

The owner can assign the two-duration regression test to Copilot on GitHub. The agent may propose one new file on a branch and open a PR. Inspect the test before authorising execution. The owner retains merge authority.

[Change brief](../.github/workflows/change-brief.md) runs separately. It reads a proposal and returns a summary. Check it against the original diff and check results. A summary cannot authorise a change. See [permissions and recovery](change-controls.md).
