# 04. Ship it

## What you'll leave with

- [ ] A definition of "shipped" that you hold yourself to
- [ ] A repeatable repo template: README, tests, CI, license, run instructions
- [ ] One project deployed to a public URL or published to a registry
- [ ] A basic monitoring and cost guard on anything that calls a paid API

## Shipped means a stranger can use it

A project is shipped when someone who is not you can find it, run or visit it, and understand what it does in under five minutes. Anything less is a draft.

> **Foreman's note:** Ship ugly, then improve. Version 0.1 in public teaches you more than version 1.0 in your drawer.

## The shipping checklist

Copy this into every project.

- [ ] Public repo with a clear name and one-line description
- [ ] README with what, why, screenshot or demo, how to run, how to test
- [ ] Licence file (MIT or Apache 2.0 are common defaults for portfolio work)
- [ ] Tests that run with one command
- [ ] CI that runs the tests on every push
- [ ] A tagged release (even `v0.1.0`)
- [ ] A live URL, a package install command, or a recorded demo if hosting is impractical
- [ ] No secrets in the repo or in history
- [ ] A `SPEC.md` and, if you used agents, an `AGENT_LOG.md`
- [ ] A proof card (see [chapter 05](05-show-the-proof.md))

## README structure that works

1. **One sentence** saying what it is and who it is for.
2. **Demo**: a GIF, screenshot or link, above the fold.
3. **Quick start**: three to five commands that work from a clean clone.
4. **How it works**: a short diagram or paragraph.
5. **Tests and evals**: how to run them and what they cover.
6. **Decisions and trade-offs**: why you chose X over Y.
7. **Limitations**: what it does not do. This builds trust.

Run the "clean clone test": clone into a new folder, follow only the README, and see if it works. If you need to fix something from memory, the README is wrong.

## Hosting without drama

You do not need a complex cloud setup for most briefs.

| You built | Easy places to put it |
|-----------|-----------------------|
| Static site or front end | Static hosting platforms with a free tier, or GitHub Pages |
| API or web app | A container host or a platform-as-a-service with a free or low-cost tier |
| CLI or library | A package registry for your language, plus GitHub releases |
| Mobile app | TestFlight or a closed testing track, plus a screen recording |
| Embedded | A short video of it running, plus the wiring diagram |
| Data or ML | A hosted notebook or static report, plus a reproducible pipeline command |

Free tiers change often. Check current limits before you rely on one. As checked on 15 November 2026, Vercel's Hobby plan includes 100 GB of fast data transfer, 1,000,000 function invocations and up to 100 deployments per day ([Vercel Hobby plan docs](https://vercel.com/docs/plans/hobby), updated 12 November 2026). Cloudflare Pages' Free plan allows 500 builds per month, 20,000 files per site and 100 projects per account ([Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/), checked 15 November 2026). Read each provider's terms on commercial use before putting a paid product on a free plan.

> **Watch out:** An app that calls a paid model API and is open to the world can be abused. Add a hard monthly spending cap at the provider, per-user rate limits, and keys stored as environment secrets. Never ship a key to the browser.

## Secrets and safety

- Put secrets in environment variables, never in code.
- Add a `.env.example` with fake values.
- Turn on secret scanning in your repo host.
- If a secret ever leaks, rotate it immediately. Deleting the commit is not enough.
- Review any agent-written deploy config for open ports, public buckets and wildcard permissions.

## Basic CI

A minimal pipeline does four things: install, lint, test, build. Add one more step for each level you climb: a security scan at L3, a deploy step at L4. Keep it under five minutes so you actually run it.

```yaml
# Sketch only. Adjust for your CI system and language.
steps:
  - install dependencies
  - run linter
  - run tests
  - build
```

Make a failing CI run block merging to main, even if you are the only contributor. It builds the habit.

## Observe what you ship

Even a small project benefits from:

- **Logs** with timestamps and request IDs.
- **A health endpoint** that a monitor can ping.
- **An uptime check** (many free options exist).
- **An error tracker** for front ends and mobile apps.
- **A cost and usage dashboard** for any paid API.

You do not need Kubernetes to show reliability thinking. A single graph of latency and error rate, with a note on what you did when it spiked, goes a long way. Project [06 CI/CD and observability](../projects/06-ci-cd-and-observability.md) walks through this.

## Release notes and versioning

Tag releases and write two lines of notes. It shows you think about users. Use semantic versioning if you publish a library: patch for fixes, minor for features, major for breaking changes.

## Keep it alive

A dead demo link on a resume is worse than none. Put a monthly reminder in your calendar to check every link. If hosting costs or maintenance become a burden, replace the live demo with a recorded one and say so in the README.

## Do this now

1. Take your latest project, even if it is small.
2. Add the missing items from the shipping checklist. Aim for everything except the proof card.
3. Run the clean clone test, ideally with a friend watching and saying nothing.
4. Tag `v0.1.0` and post the link to one person who will give you honest feedback.

---

Previous: [03. The project ladder](03-project-ladder.md) | Next: [05. Show the proof](05-show-the-proof.md)
