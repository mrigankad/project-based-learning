# 16. Pocket ledger mobile app

| Field | Value |
|-------|-------|
| Level | L1 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Mobile (also frontend) |
| Estimated hours | 8 |
| Prerequisites | Basic programming in the language of your chosen mobile framework, an emulator or a physical phone |

## Summary

Build a small mobile app that records money you lend or borrow among friends and shows who owes whom. It stores everything locally, works on one screen size and ships as an installable build you can put on a real phone. The goal is to finish the full loop on a mobile toolchain for the first time.

## What you'll learn

- Setting up a mobile toolchain and running on an emulator and a device
- Screens, navigation and list rendering
- Local persistence
- Handling the keyboard, rotation and small screens
- Producing an installable build

## Spec

Each entry has: a person's name, an amount (positive if they owe you, negative if you owe them), a note and a date.

Screens:

1. **People list:** each person with a net balance, sorted by absolute balance.
2. **Person detail:** their entries newest first, with a running balance.
3. **Add entry:** name (with suggestions from existing names), amount, note.

Worked example: entries `Asha +500`, `Asha -200`, `Ravi -150` show `Asha owes you 300` and `You owe Ravi 150`. Deleting the `-200` entry changes Asha to 500 at once.

Rules:

- Amounts are stored as integers in the smallest currency unit, never as floating point.
- Data survives killing and reopening the app.
- An empty state explains what to do when there are no entries.
- Invalid input (empty name, zero, non-numeric amount) shows an inline message and does not save.

Non-goals: accounts, sync, multiple currencies.

## Milestones

1. **Toolchain and a running hello screen (2 hours):** on emulator and on a real device.
2. **Data model and screens (3 hours).**
3. **Persistence and validation (2 hours).**
4. **Installable build, README and proof card (1 hour).**

## Acceptance criteria

- [ ] The README lets a stranger install dependencies and run the app on an emulator in one documented command sequence.
- [ ] Unit tests cover balance calculation, including a zero balance and mixed signs.
- [ ] The worked example produces the stated balances in a test.
- [ ] Killing and reopening the app keeps all entries (shown in a screen recording or a documented manual test).
- [ ] Amounts are integers in storage, and a test shows 0.1 plus 0.2 style amounts do not drift.
- [ ] Entering an empty name or a zero amount shows a message and saves nothing.
- [ ] The app is usable at the smallest emulator screen you tested, with text size at the largest system setting, without clipped content (screenshots).
- [ ] An installable build (APK, IPA via your own device, or the framework's equivalent) is produced, with the steps in the README.

## Stretch goals

- Export to CSV via the system share sheet
- Dark mode following the system setting
- Settle up: one action that adds a balancing entry

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Entries add and show | Balances correct with edge cases, input validated | Data model survives a schema change you introduced on purpose |
| Quality and tests | No tests | Logic unit tested | UI flow covered by one automated test |
| Operability and docs | Runs on your machine | Stranger can run it, build produced | Screenshots on small and large screens in the README |
| Judgment and honesty | Lists only what works | Lists what is missing | Records two things the mobile toolchain made harder than the web |

## Proof to publish

- A short screen recording of the add, kill and reopen flow
- Screenshots at two screen sizes and the largest text setting
- Time spent on toolchain setup versus on features
- What you would do differently on the second mobile project

## Starter links

- Official getting-started documentation for your chosen framework (Swift with SwiftUI, Kotlin with Compose, React Native or Flutter)
- The platform's human interface or material design guidelines
- The framework's local storage documentation
