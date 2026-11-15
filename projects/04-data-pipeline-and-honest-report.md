# 04. Data pipeline and honest report: city bike trips

| Field | Value |
|-------|-------|
| Level | L2 |
| Lane | Data and ML engineering |
| Estimated hours | 10 |
| Prerequisites | Python or similar, basic SQL |

## Summary

Build a reproducible pipeline that downloads a public bike-share trip dataset, cleans it, loads it into a local analytical database, and produces a short report that answers three questions. The twist: the report must state what the data cannot tell you.

## What you'll learn

- Idempotent ingestion and data validation
- Writing SQL for aggregation and window functions
- Data quality checks as code
- Communicating uncertainty and avoiding spurious claims

## Spec

Pick any public bike-share trips dataset from a city or operator that publishes monthly files with a licence that allows reuse. Record the source, licence and download date in the README.

Pipeline stages, run by one command (`make run` or equivalent):

1. **Extract:** download at least three months of files, skipping any already downloaded.
2. **Validate:** check schema, nulls, duplicate trip IDs, impossible values (negative duration, end before start, coordinates outside the service area). Write rejects to a `rejects` table with a reason.
3. **Load:** into DuckDB or SQLite. Re-running must not duplicate rows.
4. **Transform:** create tables for trips per day, per station and per hour of week.
5. **Report:** generate a one-page HTML or Markdown report with three charts or tables.

The three questions (pick your own if you prefer, but write them down first):

- Which stations are busiest at weekday commute hours?
- How does median trip duration vary between member and casual riders?
- Which stations frequently run out of bikes or docks, if the data allows you to infer it?

The report has a mandatory section called **What this data cannot tell us**, listing at least three limits (for example: no rider IDs, missing rebalancing trips, weather not included).

Non-goals: dashboards, orchestration frameworks, machine learning.

## Milestones

1. **Questions and spec (1 hour):** write questions, expected tables and checks before touching data.
2. **Extract and validate (3 hours):** with tests on a tiny fixture file.
3. **Load and transform (3 hours):** SQL models and tests on row counts and totals.
4. **Report and ship (3 hours):** charts, limits section, CI, proof card.

## Acceptance criteria

- [ ] Running the pipeline twice yields identical row counts and does not re-download files.
- [ ] A fixture file containing a duplicate trip ID, a negative duration and a null station is processed, and each ends up in `rejects` with the right reason (tested).
- [ ] The total number of trips in the report equals the count in the database, and a test asserts it.
- [ ] Every chart has a title, units and a stated time window.
- [ ] The report contains the "What this data cannot tell us" section with at least three items.
- [ ] A reject rate (percentage of rows rejected, by reason) is reported.
- [ ] The README records source, licence, download date and how to reproduce.
- [ ] CI runs the pipeline against the fixture and the tests.

## Stretch goals

- Add a simple forecast of daily trips and report its error on a held-out month
- Orchestrate with a scheduler and add retry logic
- Publish the report on static hosting
- Add data contracts using a schema validation library

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Report renders | Counts reconcile, checks catch the bad rows | Reconciliation across stages is automated |
| Quality and tests | Manual checks | Fixture tests and CI | Property tests on transforms, data diff on re-run |
| Operability and docs | Steps in README | One command, idempotent, documented source and licence | Runs from scratch in CI on a schedule |
| Judgment and honesty | Charts only | Limits section is specific and honest | Every claim is hedged to the evidence, with one claim you chose not to make |

## Proof to publish

- Reject rate and what it taught you about the data
- One insight and one claim you refused to make, with reasons
- Pipeline runtime and data size

## Starter links

- DuckDB documentation
- The data portal of the operator you pick (verify the licence)
- A guide to data quality checks of your choice, dated
