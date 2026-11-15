# 11. MCP server for a real tool

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | AI engineering (also backend and security) |
| Estimated hours | 12 |
| Prerequisites | [03 REST API with auth](03-rest-api-with-auth.md) or comparable API experience, [chapter 02](../guide/02-work-with-agents.md) |

## Summary

Build a Model Context Protocol (MCP) server that exposes a small system you own (a bookmarks database, a home-lab status API or a git repository) to any MCP-capable assistant. You will design tools that an agent can use correctly, protect the dangerous ones, and test the server both with a scripted client and with a real model.

## What you'll learn

- Designing tool names, descriptions and schemas that models use correctly
- Separating read tools from write tools, and gating the writes
- Testing a protocol server with a scripted client, not only by chatting with it
- Returning errors an agent can recover from
- Logging every tool call for audit

## Spec

Pick one backing system you control. The example below uses a bookmarks store in SQLite.

The server exposes:

| Tool | Kind | Behaviour |
|------|------|-----------|
| `search_bookmarks(query, limit)` | read | Full-text search, max 20 results, each with id, title, url, tags |
| `get_bookmark(id)` | read | One bookmark, or a structured "not found" error naming the closest ids |
| `add_bookmark(url, title, tags)` | write | Validates the URL scheme (http or https only), rejects duplicates |
| `delete_bookmark(id, confirm)` | write | Refuses unless `confirm` equals the exact id string |

It also exposes at least one resource (for example a read-only export of all tags) and one prompt template (for example "summarise my bookmarks on topic X").

Worked example: the assistant calls `delete_bookmark(id="42", confirm="")`. The server returns an error saying deletion needs `confirm` set to `"42"`, and writes a log line with the call, the refusal and the reason. Nothing is deleted.

Rules:

- Every tool description states what it does, what it does not do and one example input.
- Inputs are validated by schema and again in code. Tool results never contain raw stack traces.
- Write tools can be disabled with a `--read-only` flag.
- Every call is appended to a JSON Lines audit log with timestamp, tool, arguments and outcome. Secrets are redacted.

Non-goals: authentication for remote multi-user hosting (see stretch goals), a UI.

## Milestones

1. **Tool design on paper (2 hours):** list the tools, write descriptions and schemas, decide which are write tools.
2. **Server with read tools (3 hours):** working against the real store, tested with a scripted client.
3. **Write tools and guards (3 hours):** confirmation, read-only mode, audit log.
4. **Test with a real assistant and write up (4 hours):** run 10 tasks through an MCP-capable client, record what the model got wrong, fix descriptions or schemas, write the proof card.

## Acceptance criteria

- [ ] A documented command starts the server, and a scripted test client lists the tools and gets the expected names and schemas.
- [ ] Calling each tool with invalid input returns a structured error, covered by one test per tool.
- [ ] `delete_bookmark` without the correct `confirm` value deletes nothing (unit test).
- [ ] With `--read-only`, calling any write tool returns an error and the database is unchanged (test).
- [ ] A URL with a `javascript:` or `file:` scheme is rejected by `add_bookmark` (test).
- [ ] The audit log has one line per call, and a test asserts a secret-like argument is redacted.
- [ ] A table of at least 10 real assistant tasks shows the tool calls chosen, success or failure, and the fix you made for each failure.
- [ ] The README has client configuration steps that a stranger can follow.

## Stretch goals

- Add a remote transport with token authentication and per-token rate limits
- Add pagination with a cursor to search
- Publish the server as a package with a versioned changelog
- Run the same 10 tasks on a second model and compare tool-choice errors

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Tools work on the happy path | Guards enforced in code, errors structured | Adversarial inputs from a model session turned into tests |
| Quality and tests | Manual chat testing only | Scripted client tests for every tool | Protocol behaviour checked in CI as well |
| Operability and docs | Runs on your machine | Client config documented, audit log present | Read-only mode, versioning and a troubleshooting section |
| Judgment and honesty | Claims the model "just works" | Reports the tasks it failed | Explains which description changes fixed which failures, with before and after |

## Proof to publish

- The 10-task table with failures and fixes
- One tool description before and after you improved it, and how model behaviour changed
- The audit log excerpt for a refused delete
- What you chose not to expose as a tool, and why

## Starter links

- The official MCP specification and SDK documentation for your language (check the current version)
- Your assistant client's documentation on adding MCP servers
- OWASP guidance on LLM application risks, especially excessive agency
