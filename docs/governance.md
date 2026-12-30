# Which decisions need a person?

A service desk manager can ask for totals. That request gives a developer authority to change the report. It gives nobody authority to change the access rules.

| Decision | Who makes it | What to inspect |
|---|---|---|
| Approve the scope | Issue owner | Expected output, protected files and plan in the issue |
| Accept the implementation | Maintainer | Latest patch, tests, scan and unresolved review comments |
| Change an access rule | Policy owner | Separate proposal and the effect on affected tickets |
| Release or revert | Release owner | Revision, preview and a way to restore the last known behaviour |

These boundaries apply to human and AI contributions. A reviewer can miss a change in a long patch. An agent can produce several such patches before anyone reads the first one.

## What a green check means

The [workflow](../.github/workflows/checks.yml) runs the tests and checks paths. The branch ruleset on GitHub determines whether a failed check blocks a merge. Only the first of those travels with this repository. A red cross alone cannot prove that the merge was blocked.

The [decision record](engineering-decisions.md) explains why the checks cover different risks. The [control notes](change-controls.md) describe their limitations. For work delegated to Copilot see [agent responsibilities](agent-workflow.md).
