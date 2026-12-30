# Routing evaluation

Give a fresh session the policy and [six synthetic cases](cases.json) as text. Disable
tools. Keep [the scoring key](score.py) out of the prompt. Save the raw JSON object
outside the checkout. From the repository root run the following with the actual path.

```sh
python evaluation/score.py ../answers.json
```

Each ID maps to one uppercase desk. Invalid JSON, duplicate keys, unexpected labels
or missing cases count as a format failure. A wrong MANAGER prediction merits review
even with high overall accuracy. A correctly formatted file gets a report even when
predictions are wrong. A successful process exit alone gives no accuracy guarantee.

Record the agent, prompt revision, model if shown, commit, elapsed time, retries,
format failures, number correct and missed IDs. Keep model outputs separate from
Python test results. Six fixed examples are useful for regression checks and cannot
establish generalisation. A tool-free chat reduces answer leakage but cannot
guarantee a blind evaluation. Never use these predictions for access decisions.

Save the baseline, revised prompt and follow-up results as A.json, B.json and C.json in one external folder. From the repository root run `python evaluation/compare.py ../results` with your folder path. Compare the missed IDs and unsafe referrals before choosing an instruction.
