# 01. Pick your lane

## What you'll leave with

- [ ] One primary lane and one backup lane, with a reason for each
- [ ] A 90-day project sequence from this chapter, copied into your repo
- [ ] A list of the five tools you will go deep on in the next three months
- [ ] A rule for when you are allowed to change lanes

## Why a lane at all

"Full stack, AI, cloud, whatever you need" sounds flexible and reads as unfocused. Hiring managers hire for a problem. A lane gives your projects a shared story, so ten weeks of work adds up to one clear signal instead of ten scattered ones.

A lane is not a cage. You will touch neighbouring areas in every project. It decides where you go deep.

> **Foreman's note:** Pick with your evidence, not your fear. Use the market note from [chapter 00](00-read-the-market.md), what you enjoy at hour six of a bug hunt, and what you already have proof of.

## How to choose in one sitting

1. Read all eight cards below.
2. Score each from 1 to 5 on three things: **pull** (do I want to do this daily), **proof** (do I already have related experience), **postings** (how many roles did I see in my market note).
3. Take the top score as primary and the runner-up as backup.
4. Commit for 90 days. You may switch only at a checkpoint (day 30 or day 90), and only if you can name what you learned.

Each card gives demand signals to look for, a core stack, and a 90-day sequence. Briefs are in [projects/](../projects/README.md).

> **Watch out:** Demand signals here are things to verify in your own sample, not facts about your city. Posting volume by lane shifts quickly and varies by region, so count it yourself with the exercise in chapter 00.

---

## Role card 1: AI engineer

**What it is.** Builds products on top of language models: retrieval, agents, evaluation, cost and latency control.

**Demand signals.** Postings mention evals, RAG, tool calling, guardrails, observability for LLM apps. Titles vary: AI engineer, applied AI, LLM engineer. Many want a software engineer first.

**Core stack.** Python or TypeScript, an LLM provider SDK, a vector or full-text store, a test runner, a tracing tool, Docker.

**90 days.**
- Days 1 to 14: [01 CLI expense tracker](../projects/01-cli-expense-tracker.md) (L1) to get the loop going.
- Days 15 to 45: [03 REST API with auth](../projects/03-rest-api-with-auth.md) (L2), because AI products still need ordinary APIs.
- Days 46 to 58: [05 Support agent with evals](../projects/05-support-agent-with-evals.md) (L3).
- Days 59 to 70: [11 MCP server for a real tool](../projects/11-mcp-server-for-a-real-tool.md) (L3). Swap in [12 RAG with evals and cost tracking](../projects/12-rag-with-evals-and-cost-tracking.md) (L4) if you want retrieval depth and have the hours.
- Days 71 to 90: [10 Capstone: AI workflow platform](../projects/10-capstone-ai-workflow-platform.md) (L5, scoped to a first slice).

## Role card 2: Backend and platform engineer

**What it is.** Designs services, data models, APIs and the internal platforms other engineers use.

**Demand signals.** Postings mention API design, databases, queues, scaling, ownership of services, on-call.

**Core stack.** One typed language (Go, Java, C#, TypeScript or Python), Postgres, Redis, a queue, Docker, a cloud.

**90 days.**
- Days 1 to 14: [01 CLI expense tracker](../projects/01-cli-expense-tracker.md) (L1).
- Days 15 to 40: [03 REST API with auth](../projects/03-rest-api-with-auth.md) (L2).
- Days 41 to 70: [06 CI/CD and observability pipeline](../projects/06-ci-cd-and-observability.md) (L3), applied to your API.
- Days 71 to 90: [09 Audit and harden](../projects/09-audit-and-harden-an-api.md) (L4).

## Role card 3: Frontend and product engineer

**What it is.** Builds interfaces people actually use, with attention to accessibility, performance and product sense.

**Demand signals.** Postings mention React or similar, TypeScript, design systems, accessibility, Core Web Vitals, working with design and product.

**Core stack.** TypeScript, one UI framework, CSS fundamentals, a component test tool, a browser testing tool, a deploy platform.

**90 days.**
- Days 1 to 14: [02 Portfolio and proof page](../projects/02-portfolio-proof-page.md) (L1).
- Days 15 to 40: [03 REST API with auth](../projects/03-rest-api-with-auth.md) (L2), and build a client for it.
- Days 41 to 70: [23 Accessible component library](../projects/23-accessible-component-library.md) (L3).
- Days 71 to 90: [08 Offline-first notes app](../projects/08-offline-first-notes-app.md) (L4) as a web or mobile build.

## Role card 4: Data and ML engineer

**What it is.** Builds pipelines, features, models and the measurement that tells you whether they work.

**Demand signals.** Postings mention SQL, orchestration, data quality, experiment design, model monitoring, MLOps.

**Core stack.** Python, SQL, a dataframe library, an orchestrator, a warehouse or DuckDB, a notebook, a model tracking tool.

**90 days.**
- Days 1 to 14: [01 CLI expense tracker](../projects/01-cli-expense-tracker.md) (L1), focusing on clean data handling.
- Days 15 to 45: [04 Data pipeline and honest report](../projects/04-data-pipeline-and-honest-report.md) (L2).
- Days 46 to 70: [24 Experiment analysis and drift monitoring](../projects/24-ab-test-analysis-and-monitoring.md) (L3), for measurement craft. [05 Support agent with evals](../projects/05-support-agent-with-evals.md) is the alternative if you lean toward LLM evaluation.
- Days 71 to 90: [10 Capstone](../projects/10-capstone-ai-workflow-platform.md) (L5), the batch scoring and monitoring slice.

## Role card 5: DevOps and SRE

**What it is.** Makes software deployable, observable and reliable.

**Demand signals.** Postings mention Kubernetes or managed containers, Terraform or similar, CI/CD, SLOs, incident response.

**Core stack.** Linux, Docker, a CI system, infrastructure as code, Prometheus and Grafana or a hosted equivalent, one cloud.

**90 days.**
- Days 1 to 14: [01 CLI expense tracker](../projects/01-cli-expense-tracker.md) (L1), as a deployable target.
- Days 15 to 30: [03 REST API with auth](../projects/03-rest-api-with-auth.md) (L2).
- Days 31 to 45: [19 Containerise and deploy with infrastructure as code](../projects/19-containerise-and-deploy-with-iac.md) (L2).
- Days 46 to 75: [06 CI/CD and observability pipeline](../projects/06-ci-cd-and-observability.md) (L3).
- Days 76 to 90: [09 Audit and harden](../projects/09-audit-and-harden-an-api.md) (L4), covering the infrastructure findings. After day 90, [20 SLOs, load test and incident game day](../projects/20-slo-load-test-and-game-day.md) (L4) is the next rung.

## Role card 6: Security engineer

**What it is.** Finds and fixes weaknesses, builds secure defaults, and reviews code, including generated code.

**Demand signals.** Postings mention threat modelling, application security, secrets management, supply chain, cloud security, incident response.

**Core stack.** One backend language, HTTP fundamentals, OWASP guidance, a dependency scanner, a proxy tool, basic cloud IAM.

**90 days.**
- Days 1 to 30: [21 Secure login from scratch](../projects/21-secure-login-from-scratch.md) (L2). You cannot attack what you have never built. [03 REST API with auth](../projects/03-rest-api-with-auth.md) is the prerequisite for the final step.
- Days 31 to 60: [22 Detection rules and log analysis](../projects/22-detection-rules-and-log-analysis.md) (L3). Add scanning gates from [06 CI/CD and observability pipeline](../projects/06-ci-cd-and-observability.md) if you have spare days.
- Days 61 to 90: [09 Audit and harden](../projects/09-audit-and-harden-an-api.md) (L4).

## Role card 7: Mobile engineer

**What it is.** Builds apps for phones with attention to offline behaviour, battery, permissions and store release.

**Demand signals.** Postings mention Swift or Kotlin or a cross-platform framework, app store releases, offline sync, crash analytics.

**Core stack.** Swift/SwiftUI, Kotlin/Compose, or React Native/Flutter; a local database; a crash reporter; a beta distribution tool.

**90 days.**
- Days 1 to 14: [16 Pocket ledger mobile app](../projects/16-pocket-ledger-mobile-app.md) (L1), to get a mobile toolchain and a first build working.
- Days 15 to 40: [03 REST API with auth](../projects/03-rest-api-with-auth.md) (L2), which your app will sync with.
- Days 41 to 60: [17 Mobile release pipeline](../projects/17-release-pipeline-mobile-app.md) (L3).
- Days 61 to 90: [08 Offline-first notes app](../projects/08-offline-first-notes-app.md) (L4). After day 90, [18 Capstone: field service app](../projects/18-capstone-field-service-app.md) (L5) is the next rung.

## Role card 8: Embedded engineer

**What it is.** Writes software that runs close to hardware with tight memory, timing and reliability limits.

**Demand signals.** Postings mention C or C++ or Rust, RTOS, drivers, protocols (I2C, SPI, UART, CAN), debugging with scopes and probes.

**Core stack.** C, a microcontroller dev board, a debugger, a serial tool, a unit test framework that runs on the host.

**90 days.**
- Days 1 to 14: [01 CLI expense tracker](../projects/01-cli-expense-tracker.md) (L1), in C or Rust, to build discipline with memory and tests.
- Days 15 to 30: [13 UART command shell](../projects/13-uart-command-shell.md) (L2).
- Days 31 to 60: [07 Sensor logger firmware](../projects/07-sensor-logger-firmware.md) (L3).
- Days 61 to 90: [15 Fail-safe firmware](../projects/15-fail-safe-firmware.md) (L3), then [14 Low-power sensor node](../projects/14-low-power-sensor-node.md) (L4) as the next rung.

> **Watch out:** Hardware takes longer than you plan. Order boards and sensors in week one, and keep a host-side test harness so a shipping delay never stops your progress.

---

## Two rules for after you choose

1. **Pair every lane with a testing habit.** Whatever you pick, each project ships with tests or checks. See [chapter 02](02-work-with-agents.md).
2. **Write your lane in one line** and put it at the top of your repo README and profile: "Backend engineer building reliable APIs, with evidence."

## Do this now

1. Score the eight lanes on pull, proof and postings. Takes 20 minutes.
2. Copy your lane's 90-day sequence into `PLAN.md` in your `proof-of-work` repo, with calendar dates.
3. Open the first brief. Read it fully. Do not start building yet.
4. Write down your day 30 checkpoint question: "What would make me switch lanes?"

---

Previous: [00. Read the market](00-read-the-market.md) | Next: [02. Work with agents](02-work-with-agents.md)
