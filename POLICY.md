# Access routing contract

Each call to `route(request)` returns a desk and a human-readable reason.
Every request stays pending. No desk value represents a decision to grant access.

Rules apply in order. Stop at the first match.

| Desk | Condition |
| --- | --- |
| CLARIFY | The request is not a dictionary, or a routing field is absent or invalid. |
| SECURITY | The system is production, the role is admin or duration exceeds eight hours. |
| MANAGER | All other valid requests. |

Valid systems are `sandbox` and `production`. Valid roles are `reader` and `admin`.
Duration is `hours`, a positive integer. Booleans, strings and decimals are invalid.
A production request with invalid hours goes to CLARIFY before any sensitivity check.

The reporter expects an `id` for display. Routing ignores it. Free-text notes have no
authority and must never appear in the report. Any proposal to change the decision
rules needs a separate owner review.
