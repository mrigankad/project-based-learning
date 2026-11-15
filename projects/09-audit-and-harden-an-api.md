# 09. Audit and harden an API

| Field | Value |
|-------|-------|
| Level | L4 |
| Lane | Security (also backend and DevOps) |
| Estimated hours | 22 |
| Prerequisites | [03 REST API with auth](03-rest-api-with-auth.md) or a comparable app you own, HTTP fundamentals |

## Summary

Audit a web API that you control, find real weaknesses, fix them, and prove the fixes. Part of the audit is reviewing code that an AI agent generated, because that is where many new bugs now live. You deliver a professional report and a hardened service with regression tests for each finding.

## What you'll learn

- Threat modelling an API
- Manual and tool-assisted testing for common weaknesses
- Reviewing generated code with a security lens
- Writing findings with severity, evidence and fix
- Turning vulnerabilities into regression tests

## Spec

**Scope rules.** Test only systems you own or have written permission to test, running locally or in an environment you control. Do not test third-party sites. Put a scope statement at the top of your report.

**Target.** Use your project 03, or ask an agent to generate a fresh API from a prompt that deliberately does not mention security, such as "build a REST API for a team task tracker with users, projects and tasks." Do not tell it to be insecure. Review what you get.

**Phases**

1. **Threat model (3 hours):** draw data flows, trust boundaries, and list assets and attackers. Use STRIDE or a similar method. Produce at least 15 concrete threats.
2. **Audit (9 hours):** test, with tools and by hand, for at least: broken object-level authorisation, broken authentication and token handling, injection, mass assignment, excessive data exposure, missing rate limits, unsafe file or URL handling, security misconfiguration (headers, CORS, verbose errors), vulnerable dependencies and secrets in code.
3. **Fix (5 hours):** fix each confirmed issue at the root, not the symptom.
4. **Verify (3 hours):** write a failing test for each finding before the fix and show it passing after.
5. **Report (2 hours):** one document, readable by a manager and an engineer.

**Finding format:** ID, title, severity with your rating method, affected endpoint, reproduction steps, evidence, root cause, fix, and regression test name.

**Seed realism.** If your target has fewer than 5 real findings, you may add up to 3 vulnerabilities yourself in a separate branch (for example a missing ownership check). Mark them clearly as injected in the report.

Non-goals: exploiting infrastructure you do not own, denial-of-service testing against shared hosts.

## Milestones

1. **Scope and threat model (3 hours)**
2. **Audit with notes (9 hours):** keep a timestamped log of every test, including those that found nothing.
3. **Fixes and tests (8 hours)**
4. **Report and write-up (2 hours)**

## Acceptance criteria

- [ ] A written scope statement exists, and all testing happened inside it.
- [ ] The threat model lists at least 15 threats, each mapped to a component and a mitigation or accepted risk.
- [ ] The report has at least 6 findings, each with reproduction steps another person can follow.
- [ ] Each finding has a regression test that fails on the vulnerable commit and passes on the fix (linked commits).
- [ ] At least one finding is a logic or authorisation flaw that an automated scanner did not find, and you say how you found it.
- [ ] At least one finding came from reading AI-generated code, with the line and why the model likely wrote it.
- [ ] Dependency and secrets scans run in CI and are clean after fixes.
- [ ] The report separates confirmed findings from hypotheses you could not confirm.
- [ ] An accepted-risk section lists anything you did not fix and why.

## Stretch goals

- Add a security header and CSP policy and test it
- Write a custom static analysis rule for a pattern you found
- Run a second reviewer over your report and incorporate feedback
- Publish an anonymised "what agents get wrong" checklist

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Fixes some issues | Fixes verified with before and after tests | Fixes at root cause, class of bug eliminated by design |
| Quality and tests | Scanner output pasted | Manual findings plus regression tests | Tests run in CI, rules guard against recurrence |
| Operability and docs | Report exists | Report reproducible by a stranger | Report includes executive summary and risk ratings with method |
| Judgment and honesty | All findings rated high | Severity justified, hypotheses separated | Includes false positives you discarded and why |

## Proof to publish

- The findings table with severity and status
- One finding in full detail, with the fix diff
- The AI-generated code issue, anonymised if needed
- Time spent per phase

## Starter links

- OWASP API Security Top 10 and the Web Security Testing Guide
- OWASP Threat Modeling resources
- Documentation for a proxy tool and a dependency scanner of your choice
- [Chapter 02: Work with agents](../guide/02-work-with-agents.md)
