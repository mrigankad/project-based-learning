# 12. RAG with evals and cost tracking

| Field | Value |
|-------|-------|
| Level | L4 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | AI engineering (also data and ML) |
| Estimated hours | 20 |
| Prerequisites | [05 Support agent with evals](05-support-agent-with-evals.md) |

## Summary

Build question answering over a document set you did not write (a public project's documentation, or manuals under a licence that allows use), and decide every design choice by measurement. You deliver a retrieval pipeline, a labelled question set, a cost and latency ledger, and a written comparison of at least three configurations.

## What you'll learn

- Chunking, embedding and hybrid retrieval trade-offs
- Measuring retrieval separately from generation
- Building a question set with ground-truth source passages
- Token and cost accounting per query
- Reporting honest results, including where retrieval cannot help

## Spec

**Corpus.** 100 to 300 pages of documents. Record the source and licence in the repo.

**Question set.** Write at least 60 questions. Each has: the question, the passage ids that answer it, a short reference answer and a type tag. Include at least 10 unanswerable questions (the corpus does not contain the answer) and at least 10 that need two passages combined.

**Pipeline.** Ingest, chunk, index, retrieve top k, generate an answer with citations. The generator must say the answer is not in the documents when retrieval finds nothing relevant.

**Metrics.**

- Retrieval: recall at k and mean reciprocal rank (MRR) against the labelled passages.
- Answer: citation correctness (a cited passage is one of the labelled ones), refusal correctness on unanswerable questions, and a rubric-graded faithfulness score with at least 20 grades checked by hand.
- Operations: input tokens, output tokens, cost and latency per query, reported as median and p95.

**Configurations to compare (at least three).** For example: fixed-size chunks with dense search, structure-aware chunks, and keyword plus dense search with a reranker. Change one thing at a time.

Worked example: configuration B raises recall at 5 compared with A but increases cost per query because chunks are larger. Your table shows both numbers and your recommendation says which you would ship and why.

Non-goals: a polished UI, fine-tuning, a vector database cluster.

## Milestones

1. **Corpus and question set (5 hours):** written before any retrieval code.
2. **Baseline pipeline and metrics harness (5 hours):** one command runs everything and writes a results file.
3. **Three configurations compared (6 hours):** one change at a time, results table in the repo.
4. **Ledger, budget guard and write-up (4 hours):** error analysis and proof card.

## Acceptance criteria

- [ ] One documented command ingests the corpus and runs the full eval, producing a results file per run.
- [ ] The question set has at least 60 questions, including at least 10 unanswerable and at least 10 multi-passage.
- [ ] Retrieval metrics are computed without calling a generation model (a test or script shows this).
- [ ] A table compares at least three configurations on recall at k, MRR, citation correctness, cost per 100 queries and p95 latency.
- [ ] Unanswerable questions have their own reported refusal rate.
- [ ] You hand-checked at least 20 model-graded answers and report your agreement rate.
- [ ] A per-run budget cap stops the eval and reports partial results when exceeded (tested with a tiny cap).
- [ ] An error analysis lists at least 10 failed questions grouped by cause (chunking, retrieval, generation, labelling mistake).

## Stretch goals

- Add query rewriting and measure whether it helps
- Cache embeddings and answers and report the savings
- Run each question three times and report variance
- Add a freshness test: change one document and prove the index updates

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Answers most easy questions | Citations verified, unanswerable handled | Multi-passage questions handled and failures explained |
| Quality and tests | Ad hoc questions | Labelled set, retrieval and answer metrics separate | Grader validated, variance reported, labelling errors found and logged |
| Operability and docs | Runs locally | One command, cost and latency ledger | Budget guard, caching, runbook for index rebuilds |
| Judgment and honesty | Shows only the best configuration | Shows all configurations and regressions | States what the question set cannot prove and where you would not use RAG |

## Proof to publish

- The configuration comparison table with your recommendation
- Cost per 100 queries and p95 latency for the shipped configuration
- The three most instructive failures and their causes
- Your agreement rate with the model grader

## Starter links

- Your embedding and model provider's documentation (check current model names and prices on their pricing pages)
- An open source retrieval or eval library of your choice (verify it is maintained)
- Published introductions to retrieval metrics such as recall at k and MRR
