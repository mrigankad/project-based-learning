# 05. Show the proof

## What you'll leave with

- [ ] A proof card for each shipped project
- [ ] A one-page portfolio that leads with proof, not with a list of tools
- [ ] At least one technical write-up published
- [ ] A plan for your first open-source pull request

## The idea: proof beats claims

Anyone can write "experienced with distributed systems" on a resume. In 2026 anyone can also have an agent produce a repo overnight. What a reviewer cannot easily fake is a short, specific, checkable record of decisions and results. That record is the **proof card**.

> **Foreman's note:** Write for a busy engineer who has four minutes and is a little skeptical. Give them numbers, links and honesty about what broke.

## The proof card

A proof card is one page, one per project, kept in the repo as `PROOF.md` and linked from your portfolio. Use this template.

```
# Proof card: <project name>

Level: L? | Lane: <lane> | Hours: <actual> | Shipped: <date>
Links: repo, live demo, write-up

## The problem
Two sentences. Who needs this and why.

## What I built
Three bullets. What it does, the stack, what I wrote versus generated.

## How I know it works
- Tests: <count>, coverage if relevant, link to CI run
- Evals or benchmarks: the number, the method, the link
- Rubric self-score with evidence, per criterion

## What broke
One or two real failures: symptom, cause, fix, what I would do differently.

## Trade-offs and limits
What I chose not to do and why. What would break at 10x load or data.

## Agent use
Which tools, what I delegated, what I corrected. Link to AGENT_LOG.md.

## Next
The single most valuable next step.
```

The "What broke" and "Agent use" sections are what make it believable. A card with no failures reads as invented.

> **Watch out:** Never inflate numbers or invent users. If you have three testers, say three. A reviewer who catches one exaggeration discounts everything else.

## Your portfolio

Keep it to one page. Hiring managers rarely read more.

1. **Header**: your name, your lane in one line, contact link.
2. **Three to five proof cards**, newest and strongest first. Each shows a title, one sentence, one number, and links to repo, demo and card.
3. **One write-up** you are proud of.
4. **Open-source contributions**, with links.
5. **A short "how I work" paragraph** covering agents, testing and review.

Skip skill bars, stock photos and a list of fifty logos. Use a simple static site. Project [02 Portfolio and proof page](../projects/02-portfolio-proof-page.md) builds one.

Many candidates use a personal domain. It costs little and signals seriousness. Some registrars, such as [Cloudflare Registrar](https://www.cloudflare.com/products/registrar/) (checked 15 November 2026), say they charge no markup over registry and ICANN fees, so compare current prices for the extension you want.

## Write-ups

A write-up explains one hard thing you learned from a project. It can be 600 to 1,200 words. Good topics:

- How you built an eval set and what it caught.
- A bug that took you a day and how you finally found it.
- A comparison of two approaches with measurements.
- What an agent got consistently wrong in your codebase.

Structure: the problem, what you tried, what worked, numbers, what you would change. Publish on your own site first, then share it on a developer community or social platform. Posting is optional, but being findable is not. Link it from the proof card.

> **Foreman's note:** One honest post with a measured result outperforms five "Top 10 tips" posts. Specifics are the signal.

## Open-source pull requests

A merged pull request is third-party proof: someone who does not know you accepted your work. It is also the closest thing to a real job simulation.

How to land one:

1. **Find a project you already use.** You know its pain points.
2. **Start with small, clearly wanted changes.** Look for issues labelled good first issue, help wanted, or documentation fixes. Fix a typo or a broken example if that is all you can do. The first contribution is about learning the process.
3. **Read CONTRIBUTING.md** and follow it exactly, including commit style and tests.
4. **Comment on the issue first** to avoid duplicate work.
5. **Keep the PR small**: one change, one reason, tests included.
6. **Disclose AI assistance** if the project asks, and many do. Some projects ban AI-generated contributions. Respect that.
7. **Respond to review quickly and kindly.** Reviewers' time is a gift.

Do not spam. Many maintainers are overwhelmed by low-effort AI-generated pull requests, and a careless PR can hurt your name. Do not submit code you cannot explain.

Aim for one merged PR in your first six months. Record each on your portfolio with a one-line description of the change and its impact.

## Being found

- Make your GitHub profile README a mini portfolio, pointing to the proof cards.
- Pin your best repositories.
- Use the same photo and headline everywhere.
- Turn on notifications for replies. Answer every comment within a day.

## Do this now

1. Pick your best shipped project and write its `PROOF.md` using the template.
2. Find the single most interesting failure in your `AGENT_LOG.md` and outline a write-up from it, five bullets.
3. Find one open-source issue you could tackle, and comment on it.
4. Create a one-page portfolio with the proof card at the top. Publish it.

---

Previous: [04. Ship it](04-ship-it.md) | Next: [06. Get hired](06-get-hired.md)
