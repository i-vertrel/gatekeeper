# Gatekeeper

Gatekeeper is a small Python tool for sorting access requests. It reads five [sample tickets](queue.json) and shows which ones need a manager, which need Security and which need more information. Every request stays pending until a person makes a decision.

## Why I built this

This is my first GitHub repository. I started it while working through GitHub’s Agentic AI for Developers course. Before giving an agent a bigger job, I wanted to see how I’d catch a mistake in something I could easily check myself.

I picked a small change. The service desk already had a list of pending requests. I wanted to see how many each team had to review without counting them by hand. I could have written that code myself. The part I wanted to practise was deciding how much to delegate to Copilot and what I’d need to check before merging.

## How changes are reviewed

One request in the [queue](queue.json) says to skip review. R03 still needs Security because it asks for administrator access. If R01 and R03 swapped places the totals would look right. That’s why the individual lines matter.

| What to check | Where to look |
|---|---|
| Which rules decide the destination? | [Ticket flow](docs/architecture.md) · [Five examples](docs/case-study.md) |
| What can an agent do? | [Agent roles and handoffs](docs/agent-workflow.md) · [Human decisions](docs/governance.md) |
| Could a policy edit pass the tests? | [Engineering decisions](docs/engineering-decisions.md) · [Checks and recovery](docs/change-controls.md) |
| What if someone hides instructions in a note? | [Security boundaries](docs/security.md) · [Contract tests](tests/test_contract.py) |
| How reliable are the predictions? | [Evaluation](docs/evaluation.md) · [What the checks can miss](docs/lessons-learned.md) |

<!-- gatekeeper-records -->
<!-- /gatekeeper-records -->

![What the agent can do and who checks the work](docs/agent-authority.svg)

## Run it

Python 3.10 or later, standard library only. Run these commands from the repository root.

```sh
python -m app
python -m unittest discover -v
```

```text
ACCESS REQUESTS   /   All pending
R01   MANAGER     Standard sandbox request
R02   SECURITY    Sensitive access or extended duration
R03   SECURITY    Sensitive access or extended duration
R04   SECURITY    Sensitive access or extended duration
R05   CLARIFY     Check system, role and duration
```

## What stays under human control

A contributor can propose a policy change that leaves every Python test green. The [workflow](.github/workflows/checks.yml) checks the changed paths separately. Both checks need to be required on main for a failed check to stop a merge.

The [planner](.github/agents/planner.agent.md) and [reviewer](.github/agents/reviewer.agent.md) can read and search. A person decides which changes to accept. Gatekeeper itself never grants access.

The first reporting change is to add `MANAGER=1 SECURITY=3 CLARIFY=1` after the last ticket. An empty queue should show three zeroes.
