# 00. Read the market

## What you'll leave with

- [ ] A plain-language picture of what changed in engineering hiring and what did not
- [ ] A short list of demand signals you can check yourself, weekly, for free
- [ ] A one-page market note for the lane you are leaning toward
- [ ] A healthy suspicion of any single headline statistic

## The honest starting point

Nobody knows exactly how AI will reshape engineering work, and anyone selling certainty is selling something. What we can do is read the evidence, separate what is measured from what is claimed, and make decisions that hold up under several futures.

Here is what the better sources say, with dates so you can judge freshness.

- **Entry-level hiring has weakened in AI-exposed jobs.** Brynjolfsson, Chandar and Chen used ADP payroll data covering millions of US workers. The August 2025 version reported a 13% relative employment decline for workers aged 22 to 25 in the most AI-exposed occupations, such as software development and customer support. The paper, revised in August 2026 with data through June 2026, now reports that employment of 22 to 25 year olds in AI-exposed occupations is 19% below where it would be had it kept pace with less-exposed peers, with no comparable gap for experienced workers. The authors call these early descriptive indicators, not causal estimates, and find no evidence of widespread economy-wide job displacement ([Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence, Stanford Digital Economy Lab, revised August 2026](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine-six-facts-about-the-recent-employment-effects-of-artificial-intelligence/)). Press coverage such as [tech.co, 26 August 2025](https://tech.co/news/entry-level-roles-at-risk-due-to-ai-study) reported the original 13% figure.
- **The causes are mixed.** LinkedIn's Economic Graph report on US software engineer talent (February 2026) says the slowdown looks driven mainly by macroeconomic forces, and that changes in real interest rates account for most of the variation in software engineer hiring over the past decade. It also says it remains unclear whether AI or the anticipation of AI is inhibiting a recovery in entry-level software hiring, and that the lack of a rebound at the end of 2025 is not enough to conclude AI is the cause. [LinkedIn Economic Graph, U.S. Software Engineer Talent Landscape, February 2026 (PDF)](https://economicgraph.linkedin.com/content/dam/me/economicgraph/en-us/PDF/us-software-engineer-talent-landscape-2026.pdf). The Stanford authors report that their gap persists when controlling for interest-rate exposure, so the two sources differ in emphasis.
- **Employers are raising the bar for juniors.** Westby, Modestino and Cheng use US online vacancy data from Lightcast and report a 14 to 15% relative decline in junior versus senior software developer vacancies after ChatGPT's release, and higher experience requirements within the same job titles ([IZA Discussion Paper 18723, June 2026](https://www.iza.org/en/publications/dp/18723)).

Many other 2026 articles quote dramatic numbers, such as "hiring collapsed by two thirds." Those mostly trace back to blogs and aggregators that contradict one another. Treat them as unverified until you see a primary source.

> **Watch out:** A scary statistic is not a plan. Do not let a headline talk you out of the field or into a panic pivot. Use it to decide what evidence to produce.

## What seems to be true across sources

1. **The bar for "can write code" went down; the bar for "can be trusted with code" went up.** Producing a first draft is cheap. Verifying, integrating, operating and explaining it is where hiring decisions get made.
2. **Employers want proof of finished work.** A deployed project with tests and a write-up carries more weight when a resume alone is easy to inflate. We could not find a rigorous recent survey measuring how much portfolios sway software hiring, so treat this as a judgment drawn from the sources above, not a measured fact.
3. **Junior roles are scarcer, but not gone.** Some large employers have said they are expanding early-career hiring while others cut. Expect a wide spread between companies.
4. **AI-related work is a growing category, yet crowded at the surface.** Plenty of people can call an LLM API. Fewer can evaluate, monitor and secure what they build. LinkedIn reports that AI Engineers made up a share of software engineering and adjacent hires in 2025 that is 14 times higher than in 2019 and 10 times higher than in 2022, though still a small slice of total hires ([LinkedIn Economic Graph, February 2026](https://economicgraph.linkedin.com/content/dam/me/economicgraph/en-us/PDF/us-software-engineer-talent-landscape-2026.pdf)).

> **Foreman's note:** When two good sources disagree, write down the disagreement instead of picking a winner. "Unclear" is a legitimate finding, and it tells you to hedge.

## Demand signals you can check yourself

You do not need a research budget. Spend one hour a week on these.

| Signal | Where | What to record |
|--------|-------|----------------|
| Job postings in your lane | Company career pages, LinkedIn, Wellfound, regional boards | Count of postings, level, required stack, remote or not |
| Repeated skills | The same postings | Tally tools and skills in a spreadsheet; top five matter |
| Who is hiring | Layoff trackers and funding news | Companies growing versus shrinking in your region |
| What interviews ask | Forums, Glassdoor, peers | Whether AI use is allowed, take-home vs live |
| Salary ranges | Postings in jurisdictions that require them, public salary data | Low, mid, high for your level |

Sample at least 30 postings before concluding anything. Fewer than that and you are reading noise.

## Read postings like a hiring manager

For each posting, separate three layers:

- **Must have:** Appears in the title or first five bullets, and the interview will test it.
- **Nice to have:** Appears lower down. Often a wish list.
- **Boilerplate:** "Strong communication skills", "fast-paced environment". Ignore.

Then ask what problem this team is hiring to solve. A posting that mentions on-call, incident response and SLOs wants reliability. One that mentions experiments, dashboards and stakeholders wants product judgment. Write the problem in one sentence. Your project proof should answer that sentence.

## Three hedges that work in any future

1. **Be T-shaped.** One deep lane (chapter 01), enough breadth to talk to neighbours.
2. **Be evaluative.** Whatever tools exist next year, the person who can specify, test and measure outcomes stays useful.
3. **Be visible.** Public work compounds. A write-up read by ten people who matter is worth more than a private notebook of fifty exercises.

## Do this now

Spend 90 minutes on this exercise.

1. Open a spreadsheet. Collect 30 job postings for roles you could plausibly get in the next 12 months.
2. For each, record title, company type, level, location policy, and the top five skills.
3. Tally the skills. Circle the five that appear most.
4. Write a 150-word market note: "In my region, the roles I can target want X, Y and Z. They mostly ask for [level]. I have evidence for [A and B], and a gap in [C]."
5. Save it as `market-note.md` in a new public repo called `proof-of-work`. You will reuse this repo.

> **Foreman's note:** Date the note. In six months, compare it to a fresh sample. Seeing the market move teaches more than any article.

## Sources

Checked against the primary documents on 15 November 2026.

- Brynjolfsson, E., Chandar, B. and Chen, R. [Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine-six-facts-about-the-recent-employment-effects-of-artificial-intelligence/). Stanford Digital Economy Lab. Original August 2025, revised August 2026 ([PDF](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)).
- LinkedIn Economic Graph. [U.S. Software Engineer Talent Landscape](https://economicgraph.linkedin.com/content/dam/me/economicgraph/en-us/PDF/us-software-engineer-talent-landscape-2026.pdf). February 2026.
- Westby, S., Modestino, A. S. and Cheng, P. [Generative AI and the Redefinition of Entry-Level Software Work](https://www.iza.org/en/publications/dp/18723). IZA Discussion Paper 18723. June 2026.
- Mousicos, N. [Study: Entry-Level Employment Has Dropped By 13% Due to AI](https://tech.co/news/entry-level-roles-at-risk-due-to-ai-study). tech.co, 26 August 2025. Secondary coverage of the original Stanford paper.

---

Previous: none (start here) | Next: [01. Pick your lane](01-pick-your-lane.md)
