"""Find feasible whole-percent traffic splits for a candidate inference service."""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def rate(sample):
    if not isinstance(sample, dict):
        raise ValueError("expected a sample object")
    total, errors = sample["requests"], sample["errors"]
    if type(total) is not int or type(errors) is not int or not 0 <= errors <= total or total < 1:
        raise ValueError("provide positive requests and errors between zero and requests")
    return Fraction(errors, total)


def plan(data):
    baseline = rate(data["baseline"])
    candidate = rate(data["candidate"])
    budget = data["budget_bps"]
    if type(budget) is not int or not 0 <= budget <= 10000:
        raise ValueError("budget_bps must be an integer from 0 to 10000")
    allowed = []
    for share in range(101):
        mixed = (baseline * (100 - share) + candidate * share) / 100
        if mixed <= Fraction(budget, 10000):
            allowed.append(share)
    return dict(baseline_error_rate=str(baseline), candidate_error_rate=str(candidate),
                minimum_candidate_percent=min(allowed, default=None),
                maximum_candidate_percent=max(allowed, default=None))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("samples", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(plan(json.loads(args.samples.read_text(encoding="utf8"))), indent=2))
    except (ValueError, TypeError, KeyError, OSError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
