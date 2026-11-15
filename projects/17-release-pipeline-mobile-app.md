# 17. Mobile release pipeline: permissions, push and crash reporting

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Mobile (also DevOps) |
| Estimated hours | 18 |
| Prerequisites | [16 Pocket ledger mobile app](16-pocket-ledger-mobile-app.md) or any app you own, [03 REST API with auth](03-rest-api-with-auth.md) for the backend |

## Summary

Take a small app and make it release-ready: handle runtime permissions properly, receive push notifications, report crashes with readable stack traces, and publish builds to testers automatically from CI. You will deliberately break the app to prove the crash pipeline works.

## What you'll learn

- Runtime permission flows, including denial and "do not ask again"
- Push notification setup, tokens and payload handling
- Symbolication or source maps so crash reports are readable
- Signing, build variants and secrets handling
- Automated beta distribution

## Spec

Use your own app. Add these features, adapting the details to your app:

1. **Reminder notifications.** A server endpoint sends a push to a registered device. The app shows the notification and opens the right screen when tapped.
2. **A feature that needs a permission** (camera, location or notifications). The app explains why before asking, handles denial with a working fallback, and links to system settings if the permission is permanently denied.
3. **Crash and error reporting.** Crashes and handled errors reach a reporting tool with app version, build number and a readable stack trace. User identifiers are not sent.
4. **Release pipeline.** On a version tag, CI builds a signed release, runs tests, and uploads to a beta channel. Signing keys and API keys live in CI secrets, never in the repository.

Worked example: you add a hidden debug action that throws an exception. After a release build, tapping it produces a crash report showing the file and line in your code, not an obfuscated address.

Rules:

- A device token is deleted from the server after it is reported invalid.
- Notification payloads never contain personal data beyond what the screen needs.
- Debug and release builds point at different backends, selected by build variant.

Non-goals: store submission, in-app purchases.

## Milestones

1. **Permission flows (4 hours):** all four states tested: not asked, granted, denied, permanently denied.
2. **Push end to end (5 hours):** server send, device receive, tap routing.
3. **Crash reporting with readable traces (4 hours).**
4. **CI release to beta and write-up (5 hours).**

## Acceptance criteria

- [ ] A test or documented manual checklist covers the four permission states, with a screenshot of each fallback.
- [ ] Sending a push from the server shows a notification on a real device, and tapping it opens the intended screen (recording).
- [ ] Sending to an invalid token results in that token being removed (server test).
- [ ] A deliberately triggered crash in a release build appears in the reporting tool with a readable stack trace (screenshot).
- [ ] The crash report contains version and build number and no user identifiers (checked in the report payload).
- [ ] Pushing a version tag builds, tests and distributes a signed build with no manual steps beyond the tag.
- [ ] A search of the repository history for your signing key and API keys finds nothing.
- [ ] Debug and release variants use different backend URLs, and a test asserts this.

## Stretch goals

- Staged rollout to a small tester group first
- Notification actions (for example "snooze") handled in the background
- A release checklist script that fails when the changelog or version is not updated

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Push arrives on a happy path | All permission states and invalid tokens handled | Behaviour verified on two OS versions or devices |
| Quality and tests | Manual testing only | Tests for permission logic and token cleanup | Pipeline tests release builds as well as debug builds |
| Operability and docs | Local builds only | Tagged release reaches testers automatically | Rollback steps and key rotation documented |
| Judgment and honesty | Reports only the working path | Reports device or OS quirks found | Explains what crash reporting cannot tell you and the privacy choices made |

## Proof to publish

- The recording of push to tap routing
- A readable crash report next to the line of code that caused it
- The pipeline definition and a screenshot of one successful release
- One platform quirk that cost you the most time

## Starter links

- Platform documentation on notifications and runtime permissions
- The documentation of a crash reporting service of your choice
- Your platform's beta distribution documentation
