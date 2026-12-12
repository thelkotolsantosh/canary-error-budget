# FAQ

## 1. What does the planner calculate?

The smallest and largest whole-percent candidate traffic shares meeting a request error target.

## 2. Which deployment question does it answer?

It estimates how much traffic a candidate version can receive given observed failure counts.

## 3. Who would use it?

An inference service operator comparing two versions before a staged rollout.

## 4. What outcomes can it distinguish?

All shares, a bounded range, a single endpoint or no feasible split.

## 5. Which language runs the calculation?

Python handles validation and exact fraction arithmetic.

## 6. Which technologies are required?

Only standard-library JSON, fractions and command-line parsing.

## 7. What system do I need?

Use Python 3.10 or newer on a local CPU machine.

## 8. How do I install it?

Download the project and enter its root. There are no third-party dependencies.

## 9. How do I configure the target?

Set budget_bps to a whole number between zero and 10000. One basis point is 0.01%.

## 10. How do I try the example?

Run python canary.py examples/rollout.json from the checkout.

## 11. How is the repository organized?

canary.py holds the CLI and calculation, with sample counts under examples and unit tests under tests.

## 12. How are unequal sample sizes handled?

The program calculates each version’s error rate separately and weights those rates by the proposed future split.

## 13. Which inputs are required?

Provide baseline and candidate objects containing requests and errors, plus a top-level budget_bps.

## 14. How should I read null bounds?

Neither version nor any whole-percent mix can meet the supplied target at the observed rates.

## 15. Can I use my own monitoring export?

Convert each version’s aggregate counts to the sample JSON shape and use the same error definition for both.

## 16. How are bad counts handled?

The command rejects negative errors, errors exceeding requests and zero request totals.

## 17. Why can the minimum share exceed zero?

If the baseline exceeds budget, enough traffic must shift to a healthier candidate.

## 18. How can I check the upper boundary?

Multiply each observed rate by its traffic fraction and sum. Compare the result with budget_bps divided by 10000.

## 19. How do I run tests?

Run python -m unittest discover -s tests -v at the repository root.

## 20. How can I contribute?

Supply a worked example and regression test for the changed budget rule.

## 21. Which effects are excluded?

Load-dependent failures, correlated outages and uncertainty from small samples are outside the calculation.

## 22. Does this apply routing changes?

No. It reads aggregate counts locally and prints an estimate for review.

## 23. What could be added?

Confidence intervals could show how uncertainty in the observed rates affects the range.

## 24. What information should I supply?

Aggregate counts suffice. Omit request bodies, endpoint credentials and customer identifiers.

## 25. Where can I find a worked deployment scenario?

README.md explains the 20% boundary for the included two-version example.
