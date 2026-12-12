# Canary Error Budget

Estimate which whole-percent traffic splits between two model-serving versions meet a request error target. This offline planner takes measured counts and reports both ends of the feasible range, including cases where only moving traffic toward a healthier candidate can meet the target.

## Run locally

Download the repository, enter its directory and use Python 3.10 or newer. No packages, keys or service setup are needed.

    python canary.py examples/rollout.json
    python -m unittest discover -s tests -v

The example baseline failed 10 of 2,000 requests (0.5%). The candidate failed 12 of 400 (3%). With a 1% target, the feasible candidate share is 0–20%. At 20%, the expected mixed rate is exactly 1%.

## Data and interpretation

Each version requires integer requests and errors with at least one request. Set budget_bps in basis points (100 means 1%). Compare representative samples using the same definition of a failed request. canary.py weights each observed rate by its proposed traffic share and checks all 101 whole-percent splits using exact fractions. The JSON report includes both observed rates as fraction strings. Null bounds mean no split qualifies. Invalid input exits with status 2.

examples/ holds synthetic counts and tests/ covers boundary conditions. The estimate assumes each version retains its observed rate at the new load. It does not measure model quality, latency or sampling uncertainty, and sends no deployment commands. Confidence bounds and segmented traffic are potential extensions. Only aggregate counts are needed. See faq.md, CONTRIBUTING.md and LICENSE for operating details, contribution steps and licensing.
