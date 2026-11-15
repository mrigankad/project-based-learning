# 06. CI/CD and observability pipeline

| Field | Value |
|-------|-------|
| Level | L3 |
| Lane | DevOps and SRE (also backend, security) |
| Estimated hours | 14 |
| Prerequisites | A small web service with tests, such as [03 REST API with auth](03-rest-api-with-auth.md) |

## Summary

Take an existing small service and give it a production-grade delivery path: containerised build, automated tests and scans, deployment on merge, a rollback, and dashboards and alerts built around a service level objective. Then break it on purpose and write the incident report.

## What you'll learn

- Building small, reproducible container images
- Pipeline design: fast feedback, gates, promotion
- Metrics, logs and traces basics
- Defining an SLO and alerting on burn rate
- Running a blameless incident review

## Spec

### Delivery

- **Pipeline stages:** lint, unit tests, build image, scan image and dependencies, integration test against a throwaway environment, deploy to staging, smoke test, deploy to production on manual approval or tag.
- **Image:** multi-stage build, non-root user, pinned base image digest, final image under a size you set and justify.
- **Infrastructure as code** for the runtime environment (managed containers or a small cluster), checked into the repo. No clicking in consoles for anything that persists.
- **Rollback:** one documented command or button that returns to the previous version in under 5 minutes.

### Observability

- Expose Prometheus-style metrics or an equivalent: request count, error count, latency histogram.
- Structured JSON logs with request ID and no secrets.
- A dashboard showing the four golden signals: latency, traffic, errors, saturation.
- **SLO:** choose one, for example "99.5 percent of requests succeed within 500 ms over 28 days." Document the error budget.
- **Alerts:** one fast-burn alert and one slow-burn alert, each with a runbook link.

### Game day

Cause two failures on purpose in staging, for example a bad deploy that returns 500s and a dependency that is slow. Detect each by alert, roll back or mitigate, and write a one-page blameless incident review for each.

Non-goals: multi-region, service mesh, cost optimisation.

## Milestones

1. **Design (2 hours):** diagram of pipeline and environments, SLO choice and reasoning.
2. **Pipeline (4 hours):** stages 1 to 6 working with caching, under a 10 minute total.
3. **Deploy and rollback (3 hours):** infrastructure code, staging and production, tested rollback.
4. **Observe (3 hours):** metrics, dashboard, SLO, alerts.
5. **Game day and ship (2 hours):** two incidents, review documents, proof card.

## Acceptance criteria

- [ ] A push with a failing test never reaches staging (demonstrated by a linked failed run).
- [ ] Introducing a dependency with a known vulnerability fails the scan stage, and you show the run.
- [ ] The container runs as a non-root user (a test checks it).
- [ ] The pipeline from merge to staging completes in under 10 minutes, with time per stage listed in the README.
- [ ] The rollback is exercised, and its measured duration is recorded.
- [ ] The dashboard shows all four golden signals with real traffic from a load script you commit.
- [ ] The SLO, error budget and burn alert thresholds are written down with the arithmetic.
- [ ] Both game day failures fired an alert before you noticed them manually, with screenshots.
- [ ] Two incident reviews contain timeline, impact, cause, detection gap and actions.
- [ ] No secrets in the repo history (a scan job proves it).

## Stretch goals

- Canary or blue-green deployment with automatic rollback on SLO burn
- Cost report per environment
- Policy checks on the infrastructure code
- Distributed tracing across two services

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Pipeline deploys | Gates actually block bad changes, rollback works | Automatic rollback on SLO burn |
| Quality and tests | Manual checks | Scans, smoke tests and a tested rollback | Pipeline itself is tested and reproducible from scratch |
| Operability and docs | Dashboard exists | SLO, alerts and runbooks tied together | Incident reviews lead to merged improvements |
| Judgment and honesty | Tools list | SLO choice justified, limits noted | Alert noise measured and tuned |

## Proof to publish

- Pipeline time per stage and rollback time
- The SLO and the alert that fired in each game day, with screenshots
- One incident review in full
- What you would monitor differently next time

## Starter links

- Google SRE book chapters on SLOs and alerting (free online)
- Documentation for your CI system, container registry and chosen cloud
- Prometheus and Grafana documentation, or your hosted equivalent
- [Chapter 04: Ship it](../guide/04-ship-it.md)
