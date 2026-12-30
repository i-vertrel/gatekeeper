# What the checks can miss

## A successful-looking run with zero tests

A terminal opened inside a subfolder can start test discovery in the wrong place. The important evidence is how many tests actually ran. The [verification job](../.github/workflows/checks.yml) fails if the suite is empty or every discovered test was skipped.

## A correct total with two wrong referrals

Exchanging R01 and R03 leaves the totals unchanged. A test that only checks the summary would pass. Compare the printed destination on each line with the [expected requests](case-study.md).

Both examples describe failure modes. Incident notes should identify the affected revision, what was actually observed, the correction and the result of checking again.
