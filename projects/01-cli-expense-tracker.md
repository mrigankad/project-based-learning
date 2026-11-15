# 01. CLI expense tracker

| Field | Value |
|-------|-------|
| Level | L1 |
| Lane | Backend and general (also a good first project for data and DevOps) |
| Estimated hours | 6 |
| Prerequisites | Basic comfort in one language, Git |

## Summary

Build a command-line tool that records expenses in a local file, reports spending by category and month, and refuses bad input politely. You will finish with a small, tested, installable tool and your first proof card.

## What you'll learn

- Turning a one-page spec into code
- Parsing arguments and validating input
- Storing data in a file safely, including money as integers
- Writing tests before and after using an agent
- Publishing a README a stranger can follow

## Spec

Command name: `spend`.

| Command | Behaviour |
|---------|-----------|
| `spend add 12.50 --cat food --note "lunch" --date 2026-03-04` | Adds an expense. Date defaults to today. |
| `spend list --month 2026-03` | Lists expenses for the month, oldest first. |
| `spend report --month 2026-03` | Prints total and per-category totals, sorted by amount descending. |
| `spend delete <id>` | Deletes one expense by its ID. |
| `spend export --format csv` | Writes all expenses as CSV to stdout. |

Rules:

- Store amounts as integer minor units (cents), never floats.
- Data lives in one JSON or SQLite file; the path comes from an environment variable with a sensible default.
- Reject negative or zero amounts, invalid dates and unknown categories with exit code 2 and a clear message.
- Writes must not corrupt the file if the program is interrupted (write to a temp file, then rename, or use SQLite transactions).

Example report output:

```
2026-03 total: 142.80
  food        86.30
  transport   40.00
  books       16.50
```

Non-goals: multi-user, currencies, a GUI, syncing.

## Milestones

1. **Spec and skeleton (1 hour):** write `SPEC.md`, project instruction file, empty command stubs, first failing test.
2. **Add, list, delete (2 hours):** working storage with tests, including the interrupted-write case.
3. **Report and export (1.5 hours):** totals computed with integer math, CSV output with escaping.
4. **Ship (1.5 hours):** README, CI running tests, tagged `v0.1.0`, proof card.

## Acceptance criteria

- [ ] `spend add 0.10 --cat food` followed by `spend add 0.20 --cat food` then `spend report` shows exactly `0.30` for food (no float drift).
- [ ] `spend add -5 --cat food` exits with code 2 and prints an error to stderr.
- [ ] `spend add 5 --date 2026-02-30` is rejected as an invalid date.
- [ ] Killing the process during a write leaves the previous data file intact (demonstrated by a test).
- [ ] `spend export --format csv` correctly quotes a note containing a comma and a double quote.
- [ ] `spend report` for a month with no data prints a zero total, not an error.
- [ ] At least 12 automated tests pass with one command from a clean clone.
- [ ] README quick start works on a machine that is not yours.

## Stretch goals

- Monthly budgets per category with a warning when exceeded
- Recurring expenses
- Shell completion
- Package and publish to your language's registry

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Happy paths work | All acceptance criteria pass including bad input | Property or fuzz tests find no money or date bugs |
| Quality and tests | A few tests | 12 or more tests including failure cases, CI green | Tests cover the interrupted write and CSV edge cases, with clear names |
| Operability and docs | README exists | Clean clone test passes, errors are helpful | Install via package manager, usage examples in help output |
| Judgment and honesty | No design notes | Notes on file format choice and money handling | Notes include what the agent got wrong and how you caught it |

## Proof to publish

- Test count and the CI link
- One bug you found (for example a float rounding case) with the test that now guards it
- A short transcript of the tool in use
- Your `AGENT_LOG.md` highlights

## Starter links

- Your language's standard library documentation for argument parsing, date handling and file IO (check the current version)
- SQLite documentation on transactions, if you pick SQLite
- [Chapter 02: Work with agents](../guide/02-work-with-agents.md)
