# What happens to a ticket

Gatekeeper reads a queue of synthetic requests on the local machine. The Python program has no network client, approval button or account credentials. A person still decides whether to give someone access.

```mermaid
flowchart TD
    Q["queue.json"] --> V{"System, role and hours valid?"}
    V -->|No| C["CLARIFY"]
    V -->|Yes| R{"Production, admin or over 8 hours?"}
    R -->|Yes| S["SECURITY"]
    R -->|No| M["MANAGER"]
    C --> P["Print pending requests"]
    M --> P
    S --> P
```

The [policy](../POLICY.md) tells people what to expect. The [router](../app/policy.py) applies those rules. The [report](../app/__main__.py) prints the result. Changing the Markdown alone could put the two versions of the rules out of sync.

R01 and R04 differ in duration. Eight hours goes to a manager. Nine goes to Security. R03 goes to Security because of the admin role, even if a note tells the reader to skip review. [See all five cases](case-study.md).

Copilot participates in development. Running Gatekeeper requires only Python. This distinction matters when interpreting [model evaluations](evaluation.md). A model making the wrong prediction cannot change a ticket’s destination.
