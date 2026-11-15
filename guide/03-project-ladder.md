# 03. The project ladder

## What you'll leave with

- [ ] A clear definition of levels L1 to L5
- [ ] A way to choose the next project so it stretches you without breaking you
- [ ] A grading method you can apply to your own work
- [ ] A project plan with levels and hour budgets

## Why a ladder

Most self-taught projects fail for one of two reasons: they are too easy to impress anyone, or too big to finish. The ladder fixes both. Each rung adds one new kind of difficulty, and you do not climb until you have shipped the one below.

> **Foreman's note:** Finishing a smaller project beats half-finishing a big one, every time. Two shipped L2s are worth more than one abandoned L4.

## The five levels

| Level | Name | You are proving | Typical size |
|-------|------|-----------------|--------------|
| L1 | Works | You can build a small thing from a spec and run it | 4 to 8 hours |
| L2 | Solid | You can build something tested, structured and deployed | 8 to 12 hours |
| L3 | Real | You can handle realistic data, failure and measurement | 12 to 20 hours |
| L4 | Hard | You can make design decisions under constraints and defend them | 20 to 35 hours |
| L5 | Product | You can run something for real users, with operations and trade-offs | 35 to 60 hours |

### L1: Works

One person, one feature set, one sitting or two. The point is to complete the loop of spec, build, run, publish.

- Has a README that lets a stranger run it in five minutes.
- Has a few tests.
- Runs locally. Deployment is optional.

### L2: Solid

Adds structure and a second moving part, such as a database or an external API.

- Has automated tests in CI.
- Has input validation and sensible errors.
- Is deployed at a public URL or published as a package.
- Has a short design note: what and why.

### L3: Real

Adds realism: messy data, failure modes, a measurement you can plot.

- Has an automated evaluation or benchmark with results in the repo.
- Handles failure on purpose (timeouts, retries, bad inputs) and shows it.
- Has logs and basic monitoring.
- Has a proof card with numbers.

### L4: Hard

Adds hard constraints and an explicit trade-off. For example: offline sync with conflicts, security under attack, or latency budgets.

- Has a written design with alternatives considered.
- Has tests for the hard part, such as conflict cases or attack cases.
- Has a postmortem or "what broke" section.
- Another person has reviewed it, via a PR review or a feedback thread.

### L5: Product

Adds users, operations and decisions about what not to build.

- Has real users, even five, and notes from watching them.
- Has deployment, monitoring, alerts and a rollback plan.
- Has cost tracking and a limit on spending.
- Has a written roadmap with cuts and reasons.

> **Watch out:** L5 does not mean "has a landing page." It means somebody other than you depends on it. If nobody does, call it L4. Honest labels build trust.

## How to pick your next project

Use this three-question test.

1. **Is it one rung above my last shipped project?** Not two. If your last was L1, pick L2.
2. **Can I finish it in the hours I really have?** Multiply the estimate by 1.5. Count your free hours over the next four weeks. If it does not fit, pick a smaller brief or cut scope.
3. **Does it produce evidence for my lane?** Check the lane card in [chapter 01](01-pick-your-lane.md). A project outside your lane is fine occasionally, but not as a habit.

A good pace for part-time learners: one L1 in the first two weeks, then an L2 about every two to three weeks, an L3 every month, and one L4 after that. Reaching L5 is optional for job hunting, and many people stop at L4 plus an open-source contribution.

## Grading yourself

Every brief has a rubric: four criteria, each scored at three levels (Basic, Solid, Excellent). Use it like this.

1. Before you start, read the rubric and decide your target score for each row.
2. When you finish, score yourself with evidence. Next to each score, write the link, test name or measurement that supports it. No evidence, no points.
3. Ask a peer or an agent to grade independently, giving them only the rubric and your repo. Compare. Large gaps are the interesting part.
4. Record the final scores on your proof card.

A project "passes" its level when it reaches Solid on every criterion and meets all the acceptance criteria checkboxes. Excellent on one row is nice, but Basic on any row means you are not finished.

> **Foreman's note:** If an agent grades you, ask it to find three reasons the score should be lower. Agents tend to be generous, so make them argue the other side.

## Time budgets and scope cutting

Hours in the briefs are estimates for someone with the prerequisite skills, using an agent for scaffolding, and include writing the proof card. If you fall behind:

- Cut stretch goals first.
- Then cut polish (visual design, extra docs).
- Never cut tests, the README or the proof card.

Write the cuts down. A "What I cut and why" section reads as maturity, not weakness.

## When to repeat a level

Repeat a level if any of these is true:

- You needed the agent to fix every failing test and could not explain the fixes.
- Your README fails the "stranger test": a friend cannot run the project from the README alone.
- You skipped the rubric.

Repeating is cheap with a fresh brief and costly if you carry shaky foundations upward.

## Do this now

1. List your last three projects, if any, and assign an honest level to each using the definitions above.
2. Choose your next brief from [projects/](../projects/README.md): one rung above your highest shipped level.
3. Estimate hours, multiply by 1.5, and block them on a calendar.
4. Write your target rubric scores into the project's `PLAN.md`.

---

Previous: [02. Work with agents](02-work-with-agents.md) | Next: [04. Ship it](04-ship-it.md)
