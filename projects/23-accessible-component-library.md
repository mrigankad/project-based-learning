# 23. Accessible component library

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Frontend and product engineer |
| Estimated hours | 16 |
| Prerequisites | [02 Portfolio and proof page](02-portfolio-proof-page.md), one UI framework, basic CSS |

## Summary

Build six interactive components that work for keyboard and screen reader users, publish them as a small package with a documentation site, and prove accessibility with automated checks plus a manual audit. The proof is the audit, not the visuals.

## What you'll learn

- Keyboard interaction patterns and focus management
- Semantic HTML first, ARIA only where needed
- Automated accessibility testing and its limits
- Testing with a real screen reader
- Component API design and documentation

## Spec

Build these components: **Dialog (modal), Tabs, Combobox (autocomplete), Disclosure, Toast region** and **Form field with error messaging**.

Each component must:

- Be fully operable by keyboard with the interaction pattern documented by a recognised authoring guide.
- Manage focus: a dialog traps focus and returns it to the trigger on close, errors move focus or are announced.
- Respect reduced motion and work at 200 percent zoom and in forced colours mode.
- Meet contrast minimums defined by the WCAG level you target (state the version and level).
- Have a documented API, typed props, and a docs page with a live example.

Worked example: opening the dialog with the Enter key moves focus inside it. Tab cycles within it, Escape closes it, and focus lands back on the button. Screen reader output announces the dialog's name and role on open.

Rules:

- No component library as a base for the six, though you may use utilities for positioning.
- Colour is never the only carrier of meaning.
- Each component has at least one test that would fail if the keyboard behaviour were removed.

Non-goals: a theming engine, every component a design system has.

## Milestones

1. **Interaction specs (2 hours):** keyboard and focus rules written before code.
2. **Components (7 hours).**
3. **Automated and keyboard tests (3 hours).**
4. **Manual audit with a screen reader and docs (4 hours).**

## Acceptance criteria

- [ ] Each of the six components has a documented keyboard map in its docs page.
- [ ] Automated tests drive each component with the keyboard only (no mouse events) and pass.
- [ ] An automated accessibility checker runs in CI on every docs page with no violations, and the README states what such a checker cannot find.
- [ ] A manual audit table covers each component on at least one screen reader and browser combination, listing what was announced.
- [ ] The audit documents at least 5 defects the automated checker did not find, each fixed or listed as known.
- [ ] Every component is verified at 200 percent zoom and with reduced motion (screenshots or test).
- [ ] The package installs into a blank project and renders each component from the README snippet (tested in CI).
- [ ] The docs site meets a performance budget you state, and the measured result is in the README.

## Stretch goals

- Add a date picker and document why it is the hardest component to make accessible
- Test on a second screen reader and mobile screen reader
- Publish with a changelog and semantic versioning

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Components work with a mouse | Keyboard and focus behave per documented patterns | Behaviour confirmed with a real screen reader and a second reviewer |
| Quality and tests | Visual checks | Keyboard-only automated tests and a checker in CI | Regression tests added for each manually found defect |
| Operability and docs | Demo page | Typed API and docs for every component | Install test in CI, versioned releases, migration notes |
| Judgment and honesty | Claims "fully accessible" | Lists what you did not test | States the conformance level honestly and which criteria remain unproven |

## Proof to publish

- The manual audit table
- The list of defects the automated checker missed
- A recording of keyboard-only use of the dialog and combobox
- Which component took longest and why

## Starter links

- The current Web Content Accessibility Guidelines
- A recognised authoring practices guide for widget keyboard patterns
- The documentation of an automated accessibility checker and a screen reader you can run
