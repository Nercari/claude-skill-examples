# VERIFY

Merge evidence for claude-skill-examples. Paste the real output of these commands in the PR body. When behavior changes, update this file in the same PR.

## Essential check

The sample's checker and its scorer (the same two CI runs), then the tests for the scorers and the published numbers.

```
python3 check.py
python3 measurements/score.py
python3 -m unittest tests.test_merge_gate tests.test_score -q
```
