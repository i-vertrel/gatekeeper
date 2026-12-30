# Evaluating a routing instruction

Gatekeeper calculates the destination in Python. A separate comparison asks how accurately an assistant can interpret the same policy. A model prediction is never used as an access decision.

Use the [six fixed cases](../evaluation/cases.json) and keep the [scoring key](../evaluation/score.py) out of the agent’s context. Record the baseline, a change to the validation instructions and a targeted revision or repeat. Keep tool access, case order and policy constant. Record automatic model selection when the underlying model is unknown.

The most concerning mistake here is a sensitive request going to a manager. The [scorer](../evaluation/README.md) lists those errors separately. Six correct responses on familiar inputs provide limited evidence about future requests.

Measured results belong below only after the runs have been completed.
