# Review guide

## Hard stops
- Do not merge, close or edit nercari-control PR #97. Do not force-push. Do not push to main (AGENTS.md).
- Do not commit secrets or `.env` files (AGENTS.md hard stops).
- Do not change the CI token from read-only: `permissions: contents: read` in `.github/workflows/checks.yml` (commit cbeada8, "Read-only CI token").
- Keep `"merge-gate@nercari": true` in `.claude/settings.json`. That plugin denies `gh pr merge` and a push to main; `tests/test_merge_gate.py` reads the key.

## Fragile files
- `measurements/with/` and `measurements/without/`: stored model outputs. `measurements/score.py` scores them. Do not edit by hand.
- `check.py`: fails if an output has an invented `$` amount or if the README mislabels outputs.
- `.claude/settings.json`: the merge gate. Treat as RED.

## Tests that must pass
- `python3 check.py` (CI step "Static skill checks"). Run on 2026-10-21: 5/5 checks passed.
- `python3 measurements/score.py` (CI step "Score shop-reply"). Format rules: without 0/5, with 5/5. Content rules: 5/5 both.
- `python3 -m unittest tests.test_score -q`: the scorers, and the README table against the saved outputs.
