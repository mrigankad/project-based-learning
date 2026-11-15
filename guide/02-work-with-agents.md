# 02. Work with agents

## What you'll leave with

- [ ] A repeatable spec-first workflow you can run with Claude Code, Codex or any similar agent
- [ ] A code review checklist for AI-written code
- [ ] A habit of writing the test or eval before the code
- [ ] A rule for what you can and cannot say you built

## The stance

Coding agents are very good at producing code that looks right. Your job moves toward deciding what should be built, checking that it is, and being accountable for it. This chapter is tool-agnostic. The examples use terminal agents such as Claude Code and Codex, but the habits apply to any editor assistant.

> **Foreman's note:** Think of the agent as a fast, keen junior who never gets tired and never says "I'm not sure." Treat its output the way you would treat a pull request from a stranger: useful, and unproven.

## Step 1: Spec first

Before you open the agent, write a short spec in a file the agent can read, such as `SPEC.md`. Keep it under one page.

A good spec has:

- **Goal** in two sentences.
- **Non-goals**, so the agent does not wander.
- **Inputs and outputs** with one concrete example each.
- **Constraints**: language, libraries allowed, performance, security rules.
- **Acceptance criteria** as a checklist you can test.

Then ask the agent to restate the plan and list questions before writing anything. Answer the questions in the spec. This single habit removes most of the rework people blame on "bad AI."

Many agents support a project instruction file (for example `CLAUDE.md` or `AGENTS.md`). Put your build and test commands, code style, and "never do this" rules there. Short beats long. If a rule is not changing behaviour, delete it.

## Step 2: Work in small slices

Ask for one slice at a time: one endpoint, one function, one screen. After each slice:

1. Run the tests.
2. Read the diff.
3. Commit.

Small commits give you undo points. A 2,000 line change you did not read is not something you built, it is something that happened to your repo.

> **Watch out:** Do not paste secrets, customer data or private code into tools your employer or school has not approved. Check the data policy of every agent you use.

## Step 3: Review AI-written code on purpose

Read every line that ships. Use this checklist.

| Check | Question to ask |
|-------|-----------------|
| Correctness | Does it do what the spec says, including edge cases and empty inputs? |
| Invented things | Do the imported libraries, functions and flags actually exist in the version I use? |
| Security | Where does untrusted input go? Are secrets, auth and queries handled safely? |
| Error handling | What happens on timeout, bad data or partial failure? Are errors swallowed? |
| Scope creep | Did it change files I did not ask about, or add dependencies? |
| Simplicity | Is there a shorter way? Is there duplicated logic? |
| Tests | Do the tests actually fail if the code is wrong, or do they assert nothing useful? |
| Readability | Could I explain every function to an interviewer? |

If you cannot explain a block, either learn it or delete it. This is the single most important rule for interviews, covered in [chapter 06](06-get-hired.md).

## Step 4: Tests and evals are your steering wheel

Tests tell you if deterministic code is right. For anything that involves a language model, you also need **evals**: a fixed set of example inputs with expected behaviour, scored automatically or by a rubric, rerun whenever you change a prompt, model or tool.

Practical rules:

- Write the test first, watch it fail, then ask the agent to make it pass. Agents will happily write tests that mirror their own bugs, so write the important ones yourself.
- Keep a **golden set** of 20 to 50 cases from real or realistic scenarios. Include nasty ones.
- Track at least three numbers per eval run: pass rate, cost per run, latency. Start with a small set of cases you can read by hand, then grow it as you find failures.
- Use a model as a judge only with a rubric and spot-check its grades by hand.

Project [05 Support agent with evals](../projects/05-support-agent-with-evals.md) puts this into practice.

> **Foreman's note:** A failing test the agent cannot fix is information. Stop prompting and read the code. Looping the same prompt ten times is the most common way to burn an evening.

## Step 5: Know when to stop delegating

Agents are strong at boilerplate, refactors with good test coverage, scaffolding, translating between languages, and explaining unfamiliar code. They are weaker at architecture across many files, subtle concurrency, performance tuning without measurements, and anything that depends on context only you have.

When an agent gets stuck:

1. Shrink the problem to a minimal failing case.
2. Read the error yourself.
3. Ask it to explain its hypothesis before fixing.
4. If you are still stuck after 30 minutes, write the code by hand. You will learn more.

## Step 6: Own the result

Ownership means that when something breaks, the answer is not "the AI wrote it." It means:

- You can describe the design, trade-offs and known weaknesses.
- You have tests that you trust.
- You disclose AI use honestly. A line in the README such as "Built with Claude Code; I wrote the spec and tests and reviewed every change" is fine. Hiding it is not, and it is easy to get caught in a live walkthrough.
- You log what the agent got wrong. That log becomes material for your proof card.

## Keep a prompt and failure log

Create `AGENT_LOG.md` in each project. After each session, write two lines: what you asked, and what you had to correct. After three projects you will see your own patterns. That is a real skill, and it is rare.

## Do this now

1. Take [project 01](../projects/01-cli-expense-tracker.md) and write its `SPEC.md` yourself. 30 minutes.
2. Add a project instruction file with your test command and three rules.
3. Ask your agent: "Read SPEC.md. Do not write code. List your plan and any questions."
4. Answer its questions in the spec. Then have it build the first slice only.
5. Run the review checklist on the diff. Write down one thing the agent got wrong.

---

Previous: [01. Pick your lane](01-pick-your-lane.md) | Next: [03. The project ladder](03-project-ladder.md)
