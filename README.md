# PhD Automated Workflow (Basic)

A minimal, reproducible workflow for PhD researchers to run small computational experiments with one command.

## What it automates

- Load experiment input CSV
- Run baseline scoring
- Export ranked results + summary stats
- Run automatically in GitHub Actions on every push

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python workflow/run_workflow.py --input examples/experiment.csv --outdir results
```

## Outputs

- `results/ranked_results.csv`
- `results/summary.json`

## For PhD teams

- Easy to reproduce
- Easy to review in PRs
- Easy to extend with your own model features
