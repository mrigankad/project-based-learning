# 21. Secure login from scratch

| Field | Value |
|-------|-------|
| Level | L2 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Security (also backend) |
| Estimated hours | 10 |
| Prerequisites | [01 CLI expense tracker](01-cli-expense-tracker.md) or equivalent, basic HTTP knowledge |

## Summary

Build the account system of a small web app (sign up, log in, log out, reset password) the careful way, and write an attack test for each protection. You will see why each rule exists because you will try to break your own work first, then fix it.

## What you'll learn

- Password hashing with a modern, slow, salted algorithm
- Session handling and cookie flags
- Rate limiting and account lockout trade-offs
- Safe password reset tokens
- Writing a security test that fails before the fix

## Spec

Endpoints (a server-rendered app or a JSON API, your choice):

| Endpoint | Behaviour |
|----------|-----------|
| `POST /signup` | Email and password. Rejects passwords shorter than 12 characters. Does not reveal whether an email already exists |
| `POST /login` | Sets a session cookie on success. Same response shape and similar timing for unknown email and wrong password |
| `POST /logout` | Invalidates the session on the server |
| `POST /reset/request` | Always answers the same way. Sends a single-use token that expires |
| `POST /reset/confirm` | Sets a new password and invalidates all existing sessions |
| `GET /me` | Returns the current user, or 401 |

Rules:

- Passwords are hashed with a memory-hard or adaptive algorithm from a maintained library. You do not write your own cryptography.
- Session identifiers are random with enough entropy, stored hashed server side, and sent in a cookie marked HttpOnly, Secure and SameSite.
- Reset tokens are random, stored hashed, single use and expire in a short time you choose.
- After 5 failed logins for one account in 10 minutes, further attempts are delayed. State the denial of service trade-off in your design note.
- No password or token is ever written to a log.

Worked example: an attacker sends 100 login attempts for one email. The first 5 get the normal failure response, later ones receive a delay or 429, and the log shows the attempts without the submitted passwords.

Non-goals: social login, multi-factor (see stretch goals), email delivery (write to a file or console in development).

## Milestones

1. **Signup, login, sessions (3 hours).**
2. **Reset flow (2 hours).**
3. **Attack tests for each rule (3 hours):** write each attack so it fails against a naive version first.
4. **Design note and proof card (2 hours).**

## Acceptance criteria

- [ ] The database dump from a test run shows no plain text password and no plain text session or reset token.
- [ ] A test shows signup with a short password is rejected.
- [ ] A test shows login responses for an unknown email and a wrong password have the same status and body shape.
- [ ] A timing comparison of those two cases is in the README with your method and your honest conclusion.
- [ ] A test shows a reset token cannot be used twice or after it expires.
- [ ] A test shows all sessions are invalid after a password reset.
- [ ] A test shows the 6th failed login within the window is delayed or refused.
- [ ] The cookie flags are asserted in a test, and a log scan test asserts no password appears in logs.
- [ ] Each protection has a linked commit where its attack test failed before the fix.
- [ ] A dependency scan runs in CI and is clean.

## Stretch goals

- Add TOTP-based second factor with recovery codes
- Add a breached-password check using a method that never sends the full password anywhere
- Add session listing and remote logout

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Login works with hashed passwords | All rules enforced and tested | Behaviour holds under concurrent requests tested on purpose |
| Quality and tests | Happy path tests | One attack test per rule | Attack tests proven to fail on a naive version |
| Operability and docs | Runs locally | Design note with threat reasoning | Note states what the system does not protect against |
| Judgment and honesty | Claims it is secure | States trade-offs such as lockout abuse | Lists residual risks and what you would review before real users |

## Proof to publish

- The table of protections, the attack, and the test name
- The timing experiment and what it can and cannot show
- One mistake you made and how a test found it
- What you chose not to build and why

## Starter links

- OWASP cheat sheets on password storage, session management and forgot password
- Documentation of your language's maintained password hashing library
- The browser documentation for cookie attributes
