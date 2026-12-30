# Engineering decisions

## Keep routing in one place

Counting tickets could be implemented by testing each role, system and duration a second time. That would create another place to maintain the eight-hour threshold. The report should count the result of [route](../app/policy.py) instead. Check individual rows as well as the total.

## Protect policy separately from behaviour

A wording change in POLICY.md can leave every Python test green. Protect the path with a separate check. The cost is that even a typo needs separate review. A path check cannot tell whether the author had permission to change a business rule.

## Keep access decisions outside the model

The development agent can recommend edits. The CLI has no operation to grant access. An employee’s message cannot authorise a change in who reviews a request.

These are design choices. Implementation decisions and their supporting links belong in the [project record](../README.md#how-changes-are-reviewed).
