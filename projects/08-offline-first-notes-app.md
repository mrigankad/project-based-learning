# 08. Offline-first notes app

| Field | Value |
|-------|-------|
| Level | L4 |
| Lane | Mobile (also frontend and product engineering) |
| Estimated hours | 28 |
| Prerequisites | [03 REST API with auth](03-rest-api-with-auth.md) or a simple sync server, one mobile or PWA framework |

## Summary

Build a notes app that works fully offline, syncs when a connection appears, and resolves conflicts without losing anyone's edits. The user-visible feature is small. The engineering is in the sync design, which you must write down, test with hostile network conditions and defend.

## What you'll learn

- Local-first data storage and a sync log
- Conflict resolution strategies and their trade-offs
- Testing under flaky networks and clock skew
- Mobile lifecycle, background work and crash reporting
- Writing a design document with alternatives

## Spec

**App features:** create, edit, delete and search notes (title, body, tags); works in airplane mode; shows sync status per note (synced, pending, conflict).

**Sync server:** a small API with an endpoint to push local changes and pull changes since a cursor.

**Design requirements** (write these in `DESIGN.md` before coding):

- Each note has a stable client-generated ID and a version vector or per-field timestamps, and you justify the choice.
- Local changes go into an append-only outbox, replayed idempotently. Sending the same change twice must not duplicate it.
- Conflict policy: edits to different fields merge automatically. Edits to the body from two devices in conflict produce a conflict copy that the user resolves, never silent data loss.
- Deletions are tombstones that expire after a period you choose.
- Clock skew: do not trust device clocks alone. Explain your approach.

Compare at least two alternatives (for example last-write-wins, operational transforms, a CRDT) in the design, with the reason for your pick.

**Non-functional:** cold start under 2 seconds with 5,000 notes, local search under 200 ms, no data loss if the app is killed mid-sync.

Non-goals: real-time collaboration, end-to-end encryption (list it as a stretch).

## Milestones

1. **Design (5 hours):** `DESIGN.md` with data model, sync protocol, conflict table and alternatives.
2. **Local app (6 hours):** storage, UI, search, outbox, all working offline.
3. **Sync (8 hours):** server endpoints, push and pull, idempotency, conflict copies.
4. **Hostile testing (5 hours):** a test harness with two simulated devices and a lossy, reordering network.
5. **Ship (4 hours):** beta build to testers, crash reporting, demo recording, proof card, write-up.

## Acceptance criteria

- [ ] Airplane mode: create, edit and delete notes, restart the app, and all changes persist.
- [ ] Two simulated devices edit different fields of one note offline; after sync both show the merged result (automated test).
- [ ] Two devices edit the same body offline; after sync no text is lost and a conflict copy is flagged (automated test).
- [ ] Replaying the same outbox batch 3 times creates no duplicates (test).
- [ ] Killing the app mid-sync and relaunching converges to the correct state (test or scripted manual run with log).
- [ ] With 30 percent packet loss and reordering in the harness, 100 random edit sequences converge to identical state on both devices.
- [ ] Cold start and search timings measured on a mid-range device with 5,000 notes, reported in the README.
- [ ] At least 3 external testers installed a beta, and you list their feedback and your actions.
- [ ] A crash reporter is wired up and you triggered a test crash to verify it.

## Stretch goals

- End-to-end encryption of note bodies
- Shared notes between users with permissions
- A CRDT-based body merge for text
- Widget or share-sheet integration

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Works offline | Converges under conflict and replay | Converges under randomised hostile testing across many seeds |
| Quality and tests | Manual testing | Automated sync tests, simulated devices | Property-based tests with shrinking, reproducible seeds |
| Operability and docs | Runs on a device | Beta distributed, crash reports working | Sync metrics and a debug screen for support |
| Judgment and honesty | Pick without comparison | Alternatives compared, trade-offs written | Design revised after a real failure, with the revision documented |

## Proof to publish

- The convergence test results and number of seeds run
- Cold start and search timings with device model
- The design change you made after something broke
- Tester feedback summary

## Starter links

- Your platform's local database and background task documentation
- Writing on local-first software and CRDTs (pick two sources and date them)
- Your platform's beta distribution documentation (TestFlight, closed testing or equivalent)
