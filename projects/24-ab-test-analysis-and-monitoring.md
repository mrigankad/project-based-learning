# 24. Experiment analysis and drift monitoring

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Data and ML |
| Estimated hours | 14 |
| Prerequisites | [04 Data pipeline and honest report](04-data-pipeline-and-honest-report.md), basic statistics |

## Summary

Simulate an A/B experiment and a deployed model whose input data slowly changes, then analyse both honestly. You build the simulators so you know the ground truth, which lets you check whether your analysis and your monitors tell the truth, including how often they raise a false alarm.

## What you'll learn

- Sample size and power planning
- Why peeking at results breaks significance
- Confidence intervals and effect sizes in plain language
- Detecting data drift and measuring monitor false alarm rate
- Writing a decision memo with uncertainty

## Spec

**Part A: experiment.** Write a simulator of a signup funnel with a known true lift (for example the new variant converts 1.5 percentage points better than a baseline you choose). Include a segment where the effect is reversed.

- Plan sample size before running, and state the minimum detectable effect, significance level and power.
- Run the experiment 1000 times at your planned size. Report how often you detect the true lift (power achieved) and how often you declare a win when the true lift is zero.
- Show peeking: repeat with daily checks that stop at the first significant result, and report the inflated false positive rate.
- Analyse one run fully: effect, interval, segment breakdown, decision memo.

**Part B: monitoring.** Train a simple classifier on a synthetic dataset. Stream data in batches where one feature's distribution shifts gradually, and another case where labels change meaning while features stay the same.

- Implement at least two drift detectors (for example a distribution distance on a feature, and monitoring of prediction confidence).
- Report detection delay and false alarm rate over repeated runs.
- Show which of the two shifts each detector can and cannot see.

Worked example: with no true lift, daily peeking over 14 days stops early and "wins" more often than your nominal significance level. Your table reports the measured rate next to the nominal rate.

Non-goals: Bayesian machinery (see stretch goals), a full MLOps platform.

## Milestones

1. **Experiment simulator and planning (3 hours).**
2. **Power, false positive and peeking runs (4 hours).**
3. **Drift simulator and detectors (4 hours).**
4. **Decision memo and proof card (3 hours).**

## Acceptance criteria

- [ ] One documented command runs both parts with a fixed random seed and reproduces the reported tables.
- [ ] The pre-run plan states minimum detectable effect, significance level, power and the resulting sample size, with the calculation shown.
- [ ] A table shows achieved power and false positive rate over at least 1000 simulated experiments.
- [ ] A table shows the false positive rate under daily peeking next to the planned rate.
- [ ] The decision memo for one run reports an effect size with an interval, the segment finding and a clear recommendation, in under one page.
- [ ] At least two drift detectors are tested, and a table reports detection delay and false alarm rate for each shift type.
- [ ] The report states one drift type that none of your detectors found and why.
- [ ] Unit tests check the statistical functions against a known answer (for example a published example or a closed form case).

## Stretch goals

- Add a sequential testing method that allows peeking validly and compare it
- Add variance reduction using a pre-experiment covariate
- Alert routing: turn the detector into a job that opens a report when drift is flagged

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Computes a p-value | Power and false positive rates measured by simulation | Results agree with theory within a stated tolerance, differences explained |
| Quality and tests | Notebook with no checks | Statistical functions tested against known answers | Seeds, simulation counts and tolerances justified and tested |
| Operability and docs | Notebook runs for you | One command reproduces all tables | Memo readable by a non-statistician and checked by one |
| Judgment and honesty | Declares a winner | Reports the interval and the segment where the effect reverses | Describes the decision under uncertainty, including the cost of being wrong |

## Proof to publish

- The power and false positive table, and the peeking table
- The decision memo
- The drift detector comparison and the undetectable shift
- What you would need to run this on a real product

## Starter links

- Documentation for the statistics library you use
- A published introduction to power analysis and sequential testing
- The documentation of a drift detection library, if you use one (verify it is maintained)
