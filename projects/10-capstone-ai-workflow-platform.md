# 10. Capstone: AI workflow platform for a real small team

| Field | Value |
|-------|-------|
| Level | L5 |
| Lane | AI engineering and platform (data, frontend and DevOps contribute) |
| Estimated hours | 45 |
| Prerequisites | [05 Support agent with evals](05-support-agent-with-evals.md) and [06 CI/CD and observability](06-ci-cd-and-observability.md) or equivalents |

## Summary

Find a real small team (a club, a clinic front desk, a local shop, a student group) with one repetitive, text-heavy workflow, and build a small AI-assisted tool that it actually uses for at least four weeks. Examples: triaging inbound requests, drafting replies for human approval, extracting fields from forms into a spreadsheet. The goal is a product with users, operations and honest results.

## What you'll learn

- Discovering a real problem by watching people work
- Designing human-in-the-loop AI workflows
- Operating a system with users: monitoring, cost, privacy, feedback loops
- Deciding what not to build
- Measuring outcome, not activity

## Spec

**Discovery (week 1).** Interview at least 3 people on the team. Record the current workflow, time spent, and error types. Write a one-page problem statement with a baseline measurement (for example minutes per request, over a sample of at least 20 real items). Get written consent for any data you handle and agree what is never stored.

**Product requirements**

- **Human in the loop.** The AI proposes, a person approves or edits. Nothing is sent externally without approval.
- **Evals from real work.** Build an eval set of at least 50 anonymised real examples from the team, and report quality against it before and after each release.
- **Data handling.** Document what data you store, retention, and deletion. Redact personal data in logs. Provide a delete-my-data path.
- **Auth and roles** for at least two roles (for example staff and admin).
- **Observability.** Dashboards for usage, approval rate, edit distance between the AI draft and the final version, latency and cost per item.
- **Cost control.** Per-day spending cap and a fallback behaviour (queue or manual mode) when it triggers.
- **Failure handling.** Model outage, bad outputs and malformed inputs degrade to the manual workflow, never to silence.
- **Operations.** Deployed with CI, staged rollout, rollback and a runbook.

**Run it for 4 weeks** with real users. Hold a weekly 15 minute feedback check and keep a decisions log: what you built, cut and rejected, with reasons.

Non-goals: scale beyond the team, a marketing site, anything regulated that you are not qualified to handle (do not take on health or financial decisions).

## Milestones

1. **Discovery and baseline (6 hours)**
2. **Design and eval set (7 hours):** workflow design, risks, eval set, success metric.
3. **Build v1 (14 hours):** core workflow, auth, deploy, instrumentation.
4. **Pilot weeks 1 and 2 (6 hours):** fix what breaks, ship improvements weekly.
5. **Pilot weeks 3 and 4 (6 hours):** measure outcome against baseline, tune and cut.
6. **Write-up and handover (6 hours):** proof card, case study, handover docs for the team.

## Acceptance criteria

- [ ] A problem statement with a measured baseline from at least 20 real items exists.
- [ ] At least 3 real users used the tool for 4 weeks, and usage logs prove it (aggregated, anonymised).
- [ ] The eval set has at least 50 real, anonymised cases, and results are tracked per release.
- [ ] No AI output reaches an outside party without a human approval step (test and a code reference).
- [ ] A data retention and deletion path is documented and a deletion was demonstrated.
- [ ] The daily cost cap triggers in a test, and the fallback to manual mode works.
- [ ] The dashboard shows approval rate, edit distance, latency and cost per item.
- [ ] The outcome versus baseline is reported honestly, including if it was worse or unclear.
- [ ] A decisions log lists at least 5 things you cut or rejected.
- [ ] A handover document lets someone else operate it for a month, and a person on the team has read it.

## Stretch goals

- A/B test two prompts or models on live traffic with consent
- A self-serve admin page to edit the knowledge base
- Open source a sanitised version of the core with a synthetic dataset
- Present results to the team and record the Q and A

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Pilot ran | Workflow is reliable, human approval enforced, failures degrade safely | Edge cases found in pilot are turned into permanent evals |
| Quality and tests | Manual review | Real-data eval set, CI, staged rollout | Per-release regression report and automated rollback trigger |
| Operability and docs | Deployed | Dashboards, cost cap, runbook, handover docs | Team operates it unaided for a month |
| Judgment and honesty | Reports successes | Reports outcome against baseline including misses | Documents what you stopped building and a user's rejected feature |

## Proof to publish

- Baseline versus outcome with the method and sample sizes
- Eval results by release
- Cost per item and approval rate over the 4 weeks
- A candid "what users actually did" section
- Link to a short user quote, with permission

## Starter links

- Guidance on human-in-the-loop design and AI risk management from a standards body or major lab, dated
- Your model provider's documentation on data retention and enterprise privacy terms
- [Chapter 05: Show the proof](../guide/05-show-the-proof.md)
- [Chapter 04: Ship it](../guide/04-ship-it.md)
