# 02. Portfolio and proof page

| Field | Value |
|-------|-------|
| Level | L1 |
| Lane | Frontend and product engineering (useful for everyone) |
| Estimated hours | 6 |
| Prerequisites | HTML and CSS basics, Git |

## Summary

Build a fast, accessible, one-page portfolio that leads with proof cards. It works with no JavaScript framework required, deploys to static hosting, and becomes the home for everything else you ship in this guide.

## What you'll learn

- Semantic HTML and keyboard-accessible layout
- Responsive CSS without a heavy framework
- Measuring performance and accessibility with free tools
- Structuring a proof card for a reader with four minutes

## Spec

A single page at a public URL with these sections in order:

1. **Header:** your name, a one-line lane statement ("Backend engineer building reliable APIs, with evidence"), links to GitHub and email.
2. **Proof cards:** at least one, ideally three. Each card shows project title, level, one sentence, one measured number and links to repo, demo and `PROOF.md`.
3. **Writing:** list of write-ups, even if only one so far, or a "coming" note with a date.
4. **How I work:** 80 to 120 words on specs, tests, review and agent use.
5. **Footer:** last updated date.

Constraints:

- Total page weight under 300 KB excluding images you choose to add. Images are lazy-loaded and have alt text.
- Works with keyboard only, has a visible focus style, and respects `prefers-color-scheme` and `prefers-reduced-motion`.
- No tracking scripts. If you add analytics, use a privacy-respecting one and say so in the footer.
- Content comes from a `data.json` file so adding a card does not mean editing markup.

Non-goals: blog engine, CMS, animations, fancy 3D hero.

## Milestones

1. **Content first (1 hour):** write all copy and the card data in `data.json`. No code yet.
2. **Markup and layout (2 hours):** semantic structure, responsive styles, dark mode.
3. **Quality pass (1.5 hours):** accessibility and performance audit, fix findings.
4. **Ship (1.5 hours):** deploy, custom domain optional, proof card for this project.

## Acceptance criteria

- [ ] Page loads at a public URL over HTTPS.
- [ ] A Lighthouse run (or equivalent) reports 95 or higher for accessibility and performance on mobile emulation, with the report committed.
- [ ] Tab key reaches every link in a logical order, and focus is always visible.
- [ ] Page is readable at 320 px width with no horizontal scroll.
- [ ] Contrast of body text meets WCAG AA (check with a tool, record the ratios).
- [ ] Adding a new proof card requires editing only `data.json`.
- [ ] HTML validates with no errors.
- [ ] Each proof card links to a real `PROOF.md`.

## Stretch goals

- Automatic Open Graph preview image per card
- Generate the page from `data.json` at build time
- A print stylesheet that makes a one-page PDF resume view
- Add an automated accessibility test to CI

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Renders on desktop | Responsive, all links work, dark mode works | Tested in three browsers and with a screen reader |
| Quality and tests | Hand-checked | Audit report committed, issues fixed | Accessibility check runs in CI |
| Operability and docs | Deployed | HTTPS, README explains how to add a card | Automated deploy on merge to main |
| Judgment and honesty | Cards list tools | Cards state a real measured number | Cards include what broke and limits |

## Proof to publish

- Before and after audit scores
- The hardest accessibility issue you found and fixed
- Page weight, measured

## Starter links

- WCAG 2.2 quick reference at w3.org
- Browser developer tools documentation for Lighthouse and accessibility panels
- Your static host's deployment docs (verify current free tier limits)
- [Chapter 05: Show the proof](../guide/05-show-the-proof.md)
