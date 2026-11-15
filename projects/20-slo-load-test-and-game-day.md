# 20. SLOs, load test and incident game day

| Field | Value |
|-------|-------|
| Level | L4 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | DevOps and SRE (also backend) |
| Estimated hours | 24 |
| Prerequisites | [06 CI/CD and observability pipeline](06-ci-cd-and-observability.md), a deployed service with metrics |

## Summary

Define service level objectives for a service you run, measure whether it meets them under load, then break it on purpose and respond using alerts and a runbook. You deliver SLOs with error budgets, a load test with a capacity finding, and a blameless incident write-up from a game day you ran against yourself.

## What you'll learn

- Choosing service level indicators that match user experience
- Error budgets and burn-rate alerts
- Load testing with realistic traffic shapes
- Fault injection and runbooks
- Blameless post-incident writing

## Spec

**SLOs.** Write at least two: an availability or success-rate objective and a latency objective (for example a percentile under a threshold). For each, state the indicator query, the window, the target and why that target. Pick targets you can justify from your own measurements, not from copied numbers.

**Alerting.** Create at least one alert on error budget burn rate with two windows (a fast burn and a slow burn). Each alert links to a runbook page.

**Load test.** Script traffic that mixes at least three endpoints in proportions you justify. Ramp until a limit appears. Record the request rate at which latency SLO is first violated and what resource was the bottleneck.

**Game day.** Plan three failures and run them: for example kill the database connection, make a dependency slow, fill the disk or exhaust connections. For each, predict what alerts will fire, then compare with what happened.

Worked example: you predict that a slow dependency raises p95 latency and triggers the fast burn alert in under 5 minutes. Actual: the alert fired at minute 9 because your window was too long. You adjust the window and rerun.

Rules:

- Test only systems you own, and not shared hosts.
- Keep a timestamped incident log during the game day.
- Every failure you cannot detect from your dashboards is a finding.

Non-goals: chaos tooling across many services, multi-region failover.

## Milestones

1. **SLOs and dashboards (5 hours).**
2. **Burn-rate alerts and runbooks (5 hours).**
3. **Load test and capacity finding (6 hours).**
4. **Game day with three failures (5 hours).**
5. **Fixes and write-up (3 hours).**

## Acceptance criteria

- [ ] At least two SLOs are written with indicator query, window, target and justification.
- [ ] A dashboard shows current SLI values and remaining error budget.
- [ ] A fast and a slow burn alert exist, and each links to a runbook.
- [ ] The load test script is in the repo and one command runs it. A results file shows the request rate at which the latency objective first breaks.
- [ ] The bottleneck is identified with evidence (a graph or profile) and not guessed.
- [ ] Three game day failures each have: a prediction, observed alerts, time to detect and time to recover.
- [ ] At least one finding states a gap in detection or a runbook error, and the fix is merged.
- [ ] A blameless write-up covers timeline, impact on the SLO, contributing factors and action items with owners (you) and dates.

## Stretch goals

- Run the game day with another person who does not know the failures in advance
- Automate one runbook step and show time to recover drop
- Add a canary check that exercises a user journey end to end every minute

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | SLOs defined | SLOs measured and alert on burn | Alert thresholds tuned using game day results |
| Quality and tests | Single load run | Repeatable load script with a located bottleneck | Results repeated and variance shown |
| Operability and docs | Alerts exist | Runbooks tested during the game day | Runbooks revised after use, with change history |
| Judgment and honesty | Hides surprises | Reports misses between prediction and reality | Questions whether your SLO targets are right and says what would change them |

## Proof to publish

- The SLO table and the error budget graph over the test period
- The load test result with the bottleneck evidence
- The prediction versus actual table for the three failures
- The blameless write-up for the worst failure

## Starter links

- Publicly available SRE guidance on service level objectives and burn-rate alerting
- Documentation for a load testing tool of your choice
- Your metrics system's documentation on recording rules and alerting
