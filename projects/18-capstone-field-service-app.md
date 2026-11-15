# 18. Capstone: field service app with real users

| Field | Value |
|-------|-------|
| Level | L5 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Mobile, backend and platform |
| Estimated hours | 45 |
| Prerequisites | [08 Offline-first notes app](08-offline-first-notes-app.md), [17 Mobile release pipeline](17-release-pipeline-mobile-app.md), and a real group of at least 5 people who will use it |

## Summary

Build and run a mobile app for a real small group who do work away from good connectivity: for example a volunteer food bank logging pickups, a neighbourhood tree-planting group, or a small repair shop's technicians. Users capture records with photos offline, the data syncs when connectivity returns, and a small web view lets a coordinator see it. This is L5 because other people depend on it.

## What you'll learn

- Discovering what users actually need by watching them work
- Offline capture with photos, background sync and conflict handling at product level
- Running a release for real users: monitoring, rollback and support
- Cost control and data protection for a small service
- Cutting scope with reasons

## Spec

**Users.** At least 5 real people outside your household who use the app for at least 2 weeks. Get their agreement in writing (a message is enough) and tell them what data you keep.

**Core flow.** A field user creates a record (title, status, notes, optional photos), saves it with no connection, and sees a clear "waiting to sync" state. On reconnect it syncs, and the user sees success or a specific error.

**Coordinator view.** A simple web page lists records by status and shows photos and sync times. It is read-only unless you decide otherwise in your roadmap.

Worked example: a user saves three records on a train with no signal, one with two photos. When they reach signal the app syncs all three in order and the web view shows them within the time you promise in the README.

Operational requirements:

- Crash and error reporting, and a dashboard or log query showing sync failures per day.
- Alerts for sync failure rate and for backend errors, with a documented response.
- A rollback plan for a bad app release and for a bad migration.
- A monthly cost estimate and a hard spending limit on the backend and storage.
- Image uploads are size-limited and checked on the server, and the privacy note says how long photos are kept and how to delete them.

Non-goals: store-level scale, payments, features users did not ask for.

## Milestones

1. **User discovery (6 hours):** watch or interview at least 3 users, write down 5 observed problems, choose the first slice.
2. **First slice in users' hands (14 hours):** capture, offline save, sync, minimal web view.
3. **Operate and learn (13 hours):** monitoring, alerts, one real incident or a rehearsed one, two feedback rounds with changes.
4. **Harden and cut (8 hours):** rollback tested, cost limit set, roadmap with cuts.
5. **Proof card (4 hours).**

## Acceptance criteria

- [ ] At least 5 real users used the app for at least 2 weeks, with dated feedback notes in the repo (names omitted if they prefer).
- [ ] A recorded test shows records created in airplane mode, then synced after reconnecting, with no loss or duplication.
- [ ] A conflict test (the same record edited on two devices) ends in the behaviour documented in the README.
- [ ] A dashboard or query shows sync failure rate per day, and one alert rule exists with a runbook entry.
- [ ] A rollback of a bad app release and of a bad database migration was exercised once, with notes.
- [ ] A spending limit is configured, and the README lists monthly cost at current usage.
- [ ] Uploads over the size limit and files of the wrong type are rejected by the server (tests).
- [ ] The roadmap lists at least 3 things you cut or deferred, each with a reason based on user evidence.
- [ ] A deletion path exists for a user's data, with a test or documented manual check.

## Stretch goals

- Push notification to a coordinator when a record is marked urgent
- Export reports as a PDF or CSV the coordinator asked for
- A second beta group on another platform

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Offline save and sync work for you | Works for real users, conflicts handled as documented | Sync failures are diagnosed from telemetry, not guesses |
| Quality and tests | Manual testing | Offline, conflict and upload tests automated | Sync tested under flaky network simulation |
| Operability and docs | Deployed | Monitoring, alert, rollback exercised | Runbook used in a real or rehearsed incident, cost tracked monthly |
| Judgment and honesty | Reports only positive feedback | Reports complaints and what changed | Roadmap cuts justified by observed behaviour, with what users still dislike |

## Proof to publish

- The usage and feedback summary: number of users, days of use, what changed because of them
- Sync failure rate over time and the worst incident
- Monthly cost and the limit you set
- The cuts list with reasons
- An honest paragraph on whether you would call this L5 or L4 and why

## Starter links

- Your chosen mobile framework's guidance on background tasks and offline storage
- Your cloud provider's budget and alert documentation
- Published user interview guides for small projects (choose one and note the date you read it)
