# 14. Low-power sensor node with a measured power budget

| Field | Value |
|-------|-------|
| Level | L4 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Embedded |
| Estimated hours | 24 |
| Prerequisites | [07 Sensor logger firmware](07-sensor-logger-firmware.md), a way to measure current (a USB power meter at minimum, a source meter or shunt with a multimeter or scope preferred) |

## Summary

Take a sensor and radio or serial link and make it run on a battery for as long as you can justify. You design a duty cycle, use the microcontroller's sleep modes, measure real current in every state, and compare your predicted battery life with a measured one. The deliverable is a power budget you can defend with measurements.

## What you'll learn

- Sleep modes, wake sources and low-power timers
- Measuring average current when the load changes in time
- Building and checking a power budget
- Trade-offs between sample rate, transmit interval and battery life
- Finding what keeps a chip awake unexpectedly

## Spec

The node wakes on a timer, reads a sensor, stores or sends one packet, and sleeps.

Define two profiles:

| Profile | Wake interval | Payload |
|---------|---------------|---------|
| Frequent | 10 seconds | 1 reading |
| Sparse | 5 minutes | 1 reading, 12 readings batched in one transmission |

You must measure current in at least these states: deep sleep, wake and sensor read, transmit or write, and idle with peripherals clocked. Record each with the method and equipment used.

Worked example: you measure sleep current, active current and active duration. Your model says average current is the time-weighted mean across the cycle. You then log real battery or capacitor discharge over several hours and compare. The brief is about the comparison, not about hitting a target number.

Rules:

- The firmware exposes a build flag that disables sleep so you can measure the saving.
- All peripherals not in use are powered down or clock-gated, and the code states which.
- Time between wake events is bounded and the drift of the low-power clock is measured over at least one hour.

Non-goals: certified radio design, custom PCBs.

## Milestones

1. **Baseline (4 hours):** the node works with no sleep, current measured.
2. **Sleep and wake (8 hours):** deep sleep with timer wake, sleep current measured and compared with the datasheet.
3. **Power budget and profiles (6 hours):** model for both profiles, measurements for each state.
4. **Long run and write-up (6 hours):** measured discharge or long-run energy test compared with prediction, proof card.

## Acceptance criteria

- [ ] A table lists measured current for each state, with equipment, method and number of samples.
- [ ] A model spreadsheet or script computes average current for both profiles from the measured states.
- [ ] The no-sleep build and the sleep build are both reproducible from one flag, and the measured difference is in the README.
- [ ] A long run of at least 4 hours records data, and the README compares predicted and measured energy use and explains the gap.
- [ ] Wake interval drift is measured over at least one hour and reported in parts per million or percent.
- [ ] At least one case of unexpected high sleep current is documented, with the cause you found.
- [ ] Missed or duplicated readings are counted over the long run and reported.
- [ ] The README states the toolchain version and flashing steps, and a reviewer left feedback in a linked pull request or issue.

## Stretch goals

- Add adaptive sampling: wake more often when the reading changes fast
- Write a battery life estimator for another cell size and check it against a second test
- Add a brownout test and show the node recovers cleanly

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Node sleeps and wakes | Both profiles meet their intervals with no lost readings | Drift characterised and compensated or bounded |
| Quality and tests | Single current reading | Per-state measurements with method | Measurement error estimated, results repeated on a second run |
| Operability and docs | Runs on the bench | Flags, wiring and measurement setup documented | Another person reproduced a measurement from your notes |
| Judgment and honesty | Quotes datasheet figures only | Reports gap between model and measurement | Explains the gap, lists what the meter could not see |

## Proof to publish

- The per-state current table and the average current for each profile
- Predicted versus measured energy, with your explanation of the gap
- A trace, screenshot or log of one wake cycle
- The unexpected-current story: symptom, hunt, cause

## Starter links

- The low-power chapter of your microcontroller's reference manual
- The datasheet for your sensor and any radio
- Your measurement tool's manual, to understand its range and burden voltage
