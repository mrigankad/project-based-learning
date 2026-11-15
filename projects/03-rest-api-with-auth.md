# 03. REST API with auth: a shared reading list

| Field | Value |
|-------|-------|
| Level | L2 |
| Lane | Backend and platform (also security, mobile, frontend) |
| Estimated hours | 10 |
| Prerequisites | [01](01-cli-expense-tracker.md) or equivalent, basic SQL |

## Summary

Build a JSON API for a shared reading list. Users sign up, log in, add books, and share lists with other users. You will practise data modelling, authentication, authorisation, validation and tests, then deploy it with a public API doc.

## What you'll learn

- Designing resources and status codes
- Password hashing and token-based sessions
- Authorisation: who may touch which row
- Database migrations and integration tests
- Writing an OpenAPI description

## Spec

Resources: `users`, `lists`, `items`, `shares`.

| Method and path | Behaviour |
|-----------------|-----------|
| `POST /auth/signup` | Create user with email and password (min 12 chars). Returns 201. |
| `POST /auth/login` | Returns a short-lived access token and a refresh token. |
| `POST /lists` | Create a list owned by the caller. |
| `GET /lists` | Lists the caller owns or has been shared. Paginated with a cursor. |
| `POST /lists/{id}/items` | Add `{title, author, status}`. Status is `want`, `reading` or `done`. |
| `PATCH /items/{id}` | Update status or notes. |
| `POST /lists/{id}/shares` | Share with another user as `viewer` or `editor`. |
| `GET /healthz` | Returns 200 when the database is reachable. |

Rules:

- Passwords stored with a slow, salted hash from a maintained library. Never log passwords or tokens.
- A user must never see or change a list they do not own or were not shared on. Return 404, not 403, for lists they cannot see.
- Viewers cannot modify. Editors cannot share further or delete the list.
- Validate all input and return errors as `{ "error": { "code", "message" } }`.
- Limit login attempts per account and IP.

Non-goals: OAuth providers, email verification, front end.

## Milestones

1. **Design (1.5 hours):** `SPEC.md`, data model diagram, OpenAPI sketch, permission table.
2. **Core and auth (3 hours):** migrations, signup, login, token verification.
3. **Lists, items, shares (3 hours):** endpoints with permission checks and tests.
4. **Ship (2.5 hours):** CI, deployment, rate limiting, OpenAPI file served at `/docs`, proof card.

## Acceptance criteria

- [ ] Signup with an 8 character password returns 422 and a clear error.
- [ ] User B requesting user A's private list by ID receives 404.
- [ ] A viewer sending `PATCH /items/{id}` receives 403 and the row is unchanged (test checks the database).
- [ ] After 10 failed logins in a minute, the 11th attempt returns 429.
- [ ] Expired access tokens are rejected; the refresh token issues a new one and the old refresh token no longer works.
- [ ] `GET /lists?limit=2` returns a `next_cursor` and following it returns the remaining items with no duplicates.
- [ ] Database migrations apply from empty and roll back cleanly.
- [ ] At least 25 integration tests run in CI against a real test database.
- [ ] Public `/docs` renders from the OpenAPI file and examples match real responses.

## Stretch goals

- Role-based access for an admin user
- Idempotency keys for item creation
- Structured logs with request IDs
- Containerise and add a docker compose file with the database

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | CRUD works for the owner | Permissions enforced for all roles and verified by tests | Tests include enumeration and token reuse attacks |
| Quality and tests | Some unit tests | 25 or more integration tests, CI green, migrations tested | Test data factories, coverage report, mutation spot check |
| Operability and docs | Runs locally | Deployed, health check, OpenAPI docs | Rate limits, structured logs, runbook |
| Judgment and honesty | No notes | Notes on token design and trade-offs | Threat notes listing known gaps |

## Proof to publish

- Permission matrix and the test names that prove each cell
- One authorisation bug you introduced or the agent did, and how a test caught it
- Latency of `GET /lists` on 10,000 seeded rows, with method

## Starter links

- OWASP Cheat Sheet Series: Authentication, Password Storage, Authorization
- OpenAPI Specification documentation
- Your framework's testing guide
- [Chapter 02: Work with agents](../guide/02-work-with-agents.md)
