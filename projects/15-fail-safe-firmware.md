# 15. Fail-safe firmware: watchdog, power loss and safe configuration

| Field | Value |
|-------|-------|
| Level | L3 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Embedded |
| Estimated hours | 16 |
| Prerequisites | [13 UART command shell](13-uart-command-shell.md) or [07 Sensor logger firmware](07-sensor-logger-firmware.md) |

## Summary

Make firmware that survives the things real devices suffer: hangs, resets in the middle of a write and corrupted settings. You build a configuration store that cannot be left half written, a watchdog strategy that catches real hangs, and a fault-injection test that proves both.

## What you'll learn

- Atomic updates to non-volatile storage
- Watchdog design, including what not to do
- Reset cause detection and boot counters
- Fault injection on the host and on hardware
- CRC protection and versioned data layouts

## Spec

The device stores a settings record (for example a sample interval, a name and a calibration offset) in non-volatile memory (flash or EEPROM, or an emulated page on your board).

Storage rules:

- Two copies are kept. Each has a version counter, a payload and a CRC.
- A write goes to the older copy and is valid only when its CRC is complete. A power loss during a write must leave the previous valid copy intact.
- At boot, the firmware picks the valid copy with the highest counter. If neither is valid it loads documented defaults and records the event.

Watchdog rules:

- The watchdog is fed only when all critical tasks have reported progress since the last feed, not from a timer interrupt.
- On boot the firmware reads and stores the reset cause. A `status` command prints reset cause, boot count and the last 5 recorded faults.
- Three watchdog resets in a row boot into safe mode (settings defaults, no peripherals except the console).

Worked example: you pull power while the settings are being written, 200 times at random moments. After each reboot the device reports either the old settings or the new ones, never a mixture. The test output shows the count of each.

Non-goals: wear levelling for large data, secure boot.

## Milestones

1. **Storage format and host tests (4 hours):** two-copy store with a fault-injecting fake flash, tested on the host.
2. **Hardware storage (4 hours):** same logic on real non-volatile memory.
3. **Watchdog and reset cause (4 hours):** progress-based feeding, a deliberately hung task, safe mode.
4. **Power-pull test and write-up (4 hours):** automated or scripted interruption, results, proof card.

## Acceptance criteria

- [ ] Host tests simulate power loss at every byte boundary of a write, and all outcomes are old settings or new settings, never partial.
- [ ] A test corrupts each copy in turn and the firmware still boots with the other valid copy.
- [ ] A test with both copies corrupted loads defaults and records the event.
- [ ] A command or build flag deliberately hangs one task, and the board resets within the watchdog timeout (measured and reported).
- [ ] After three consecutive watchdog resets the device starts in safe mode, shown in a terminal capture.
- [ ] A power-interruption campaign of at least 100 cycles on real hardware reports old, new and invalid counts.
- [ ] `status` shows reset cause, boot count and the last 5 faults across a reboot.
- [ ] The README documents the memory layout with offsets, sizes and the CRC polynomial used.

## Stretch goals

- Add a settings schema version with a migration from the previous format
- Log faults into a small ring log that survives resets
- Test brownout behaviour using a bench supply ramp

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Settings persist across a reboot | Power loss never produces mixed settings in tests | Hardware campaign agrees with the host simulation |
| Quality and tests | Manual reset testing | Host fault injection covers every write boundary | Campaign automated and run in a repeatable script |
| Operability and docs | Works on your board | Layout and CRC documented | Safe mode and recovery steps written for a field technician |
| Judgment and honesty | Claims "it cannot corrupt" | States what failure modes are covered | Lists failure modes not covered, such as flash wear or a stuck write |

## Proof to publish

- The power-pull campaign result table
- The memory layout diagram
- The watchdog timing measurement and the hung-task capture
- One failure the testing found in your own design

## Starter links

- Your microcontroller's reference manual chapters on flash or EEPROM and on the watchdog
- A published CRC reference with test vectors
- Articles on atomic updates for embedded storage (verify the source and date)
