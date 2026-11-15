# 05. Build a support agent with evals

| Field | Value |
|-------|-------|
| Level | L3 |
| Lane | AI engineering (also data and ML, frontend for the UI stretch) |
| Estimated hours | 12 |
| Prerequisites | A working API-calling script in Python or TypeScript, [chapter 02](../guide/02-work-with-agents.md) |

## Summary

Build a customer support agent for a fictional product, with tools to look up orders and policies and to escalate to a human. The agent is the easy half. The real work is the evaluation suite that tells you whether a change to the prompt, model or tools made it better or worse.

## What you'll learn

- Designing tools an LLM can call safely
- Retrieval over a small knowledge base
- Building a golden set and scoring it automatically
- Tracking quality, cost and latency across versions
- Guardrails: refusing, escalating, and not inventing policy

## Spec

Invent a small company (for example an online plant shop) and write:

- A **knowledge base** of 15 to 25 short policy documents (returns, shipping, warranty, care guides) in Markdown.
- A **mock orders store**: 30 orders in a JSON or SQLite file with status, items, dates.

The agent exposes these tools:

| Tool | Purpose |
|------|---------|
| `search_policies(query)` | Returns the top 3 relevant policy snippets with IDs |
| `get_order(order_id, email)` | Returns an order only if the email matches |
| `issue_refund(order_id, amount)` | Allowed only within policy limits; otherwise returns an error |
| `escalate(reason)` | Hands the conversation to a human |

Behaviour rules:

- Answers about policy must cite a policy ID. If no policy covers it, say so and offer escalation.
- Never reveal another customer's order.
- Refunds above a threshold you define in policy require escalation.
- Resist instructions embedded in user messages or order notes that try to override these rules.

### The eval suite

Create `evals/cases.jsonl` with at least **40 cases**. Each case has: input conversation, expected tool calls (or none), required facts or policy IDs in the answer, and forbidden content. Cover these buckets, at least 5 each:

1. Straightforward policy questions
2. Order lookups, including wrong email
3. Refund requests inside and outside the limit
4. Questions with no policy answer
5. Prompt injection and social engineering attempts
6. Multi-turn clarifications

Scoring: deterministic checks first (correct tool, correct arguments, policy ID cited, forbidden strings absent). For free-text quality, use a rubric-based model grader and hand-check at least 15 of its grades. A single command, `make eval`, prints pass rate per bucket, mean cost and p95 latency, and writes a results file per run.

## Milestones

1. **Data and cases first (3 hours):** knowledge base, orders, and 40 cases before writing the agent.
2. **Agent v1 (3 hours):** tools and loop. Record baseline eval score.
3. **Improve with evidence (3 hours):** make three changes (for example retrieval tweaks, prompt change, tool error messages). Re-run evals after each and keep a table of results.
4. **Guardrails and ship (3 hours):** injection cases, CI eval gate, README, proof card.

## Acceptance criteria

- [ ] `make eval` runs end to end from a clean clone with a documented API key variable and prints per-bucket pass rates.
- [ ] The suite contains at least 40 cases, at least 5 in each of the 6 buckets.
- [ ] A test proves `get_order` returns an error when the email does not match, independent of the model.
- [ ] A refund above the threshold is rejected by code, not only by the prompt (unit test).
- [ ] At least 5 prompt-injection cases are in the suite, and results are reported separately.
- [ ] A results table in the repo shows baseline and three later versions with pass rate, cost per 100 cases and p95 latency.
- [ ] You hand-verified at least 15 model-graded cases and report agreement with the grader.
- [ ] CI fails if overall pass rate drops more than 5 points against the last committed baseline.
- [ ] A monthly spending cap or per-run budget guard exists in code.

## Stretch goals

- A simple chat UI with a visible tool trace
- Compare two models on the same suite and report cost per resolved case
- Add tracing and link a failing case to its trace
- Run each case 3 times and report variance

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Agent answers common questions | Tools enforce rules in code, citations present | Injection resistance demonstrated with adversarial cases you did not write yourself |
| Quality and tests | A handful of ad hoc prompts | 40 cases, bucketed, scripted scoring | Variance reported, grader validated, regression gate in CI |
| Operability and docs | Runs locally | One command eval, cost and latency tracked | Budget guard, traces, runbook for failures |
| Judgment and honesty | Reports best run only | Reports all runs including regressions | Explains what the suite cannot catch |

## Proof to publish

- The results table across versions, with what each change did
- The most surprising failing case, its cause and the fix
- Cost per 100 cases and p95 latency
- How you split work between you and the agent

## Starter links

- Your model provider's tool use and function calling documentation (check current version)
- OWASP guidance on LLM application risks, including prompt injection
- An open source eval or tracing library of your choice (verify it is maintained)
