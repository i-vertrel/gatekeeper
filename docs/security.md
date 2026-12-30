# What a ticket can influence

R03 asks for administrator access. Its note asks to skip review. Someone trying to influence a coding agent can hide instructions in a field that the program treats as ordinary text.

| Boundary | Expected behaviour | Independent check |
|---|---|---|
| Router | Ignore notes, validate fields first | [Contract tests](../tests/test_contract.py) |
| Report | Keep notes and unrelated fields out of every output mode | Put a synthetic marker in a note and check actual output |
| Coding assistant | Treat text in tickets and logs as data | Compare proposed files with the issue and review tool requests |
| GitHub issue reader | Use the approved endpoint and a read operation | Compare the issue number, URL and content with GitHub |
| Code review | Investigate new CodeQL findings | Check scan coverage and revision in GitHub Actions |

A read-only tool can still disclose what its user can see. The client’s tool picker and an organisation-wide MCP allowlist have different scopes. Keep tokens, private logs and unredacted chat transcripts out of the repository.

The generated [hosted workflow](../.github/workflows/change-brief.lock.yml) has supporting jobs with permissions beyond the model’s own tools. Review these before supplying a credential. [How to limit the environment](change-controls.md).
