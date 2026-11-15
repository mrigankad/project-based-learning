# 22. Detection rules and log analysis

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Security (also data and ML) |
| Estimated hours | 15 |
| Prerequisites | [03 REST API with auth](03-rest-api-with-auth.md) or a service you own with access logs, basic scripting, SQL helpful |

## Summary

Build a small detection pipeline that reads logs from a service you control, flags suspicious behaviour with rules you write, and measures how many alerts are right. You generate your own attack traffic against your own service, label it, and report precision and recall honestly, including the attacks you missed.

## What you'll learn

- What useful security logging looks like and where yours falls short
- Writing detection rules for common behaviours
- Generating labelled attack and normal traffic
- Measuring false positives and missed detections
- Tuning without overfitting to your own test data

## Spec

**Target.** A web service you own, running locally or in a lab you control. Put a scope statement in the README: only your own systems.

**Log format.** Structured access and authentication logs with timestamp, source, user if known, route, status code and a request identifier.

**Traffic.**

- Normal: a script that behaves like ordinary users for at least 20 minutes of simulated time, with several behaviours (browsing, uploading, occasional typos in passwords).
- Attack: scripted scenarios, at least 5 from: credential stuffing against login, password spraying across many accounts, enumeration of object ids, repeated 403 probing of admin routes, path traversal attempts, sudden large data export by one account.
- Every event is labelled normal or attack in a separate ground truth file the detector cannot read at run time.

**Detector.** A script reads logs and emits alerts with: rule name, entity, time window, evidence lines and severity. At least 6 rules, each in its own file with a one paragraph description of what it detects and what benign behaviour might trigger it.

Worked example: a spraying rule fires when one source tries 10 or more distinct accounts with fewer than 3 attempts each in 5 minutes. A user who mistypes their own password five times does not fire it, and the test shows that.

Non-goals: machine learning anomaly detection (see stretch goals), a SIEM deployment.

## Milestones

1. **Logging review (2 hours):** can your logs answer who, what, when and from where? Fix gaps.
2. **Traffic generator and labels (4 hours).**
3. **Rules and first results (5 hours):** precision and recall per rule.
4. **Tune, hold out and report (4 hours):** tune on one half of the data, evaluate on a fresh run.

## Acceptance criteria

- [ ] One documented command generates labelled traffic and logs, and another runs the detector on them.
- [ ] At least 6 rules exist, each with a description including a benign case that could trigger it.
- [ ] Each rule has a unit test with one attack input that alerts and one benign input that does not.
- [ ] A results table shows true positives, false positives and missed attacks per scenario.
- [ ] Rules were tuned on one run and evaluated on a different freshly generated run, and both results are reported.
- [ ] Alerts include evidence lines a reviewer can follow back to the raw log entry.
- [ ] A section lists every attack scenario the rules missed and why.
- [ ] At least one logging gap you found is fixed in the service, with a before and after example.

## Stretch goals

- Add a statistical baseline rule and compare it with your thresholds
- Map each rule to a published attack technique catalogue
- Add alert deduplication and report how many fewer alerts reach the reviewer

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Rules fire on attacks | Few false positives on normal traffic, evidence attached | Hold-out results close to tuning results, gap explained |
| Quality and tests | Manual checks | Unit tests per rule, labelled data | Generator seeded and deterministic, scenarios versioned |
| Operability and docs | Script runs for you | Stranger can reproduce the table | Runbook says what an analyst should do for each alert |
| Judgment and honesty | Reports only detections | Reports misses and false positives | States how your own traffic generator biases the results |

## Proof to publish

- The per-scenario results table with the hold-out run
- Two rules that failed, why, and what changed
- The missed attack list
- The logging gaps you found in your own service

## Starter links

- Your service's logging documentation and a log format standard of your choice
- A public catalogue of attacker techniques
- Documentation for a rule format used in the industry (verify which is current)
