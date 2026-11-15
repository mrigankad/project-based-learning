# 07. Sensor logger firmware

| Field | Value |
|-------|-------|
| Level | L3 |
| Lane | Embedded |
| Estimated hours | 16 |
| Prerequisites | C or Rust basics, a microcontroller dev board with a temperature or similar I2C sensor, a USB cable |

## Summary

Write firmware that samples a sensor on a fixed schedule, buffers readings, handles faults, and streams framed, checksummed records to a host over a serial port. A host-side tool decodes them. The hard part is correctness under timing and failure, and proving it without a lab.

## What you'll learn

- Separating hardware access from logic so the logic is testable on a laptop
- Timer-driven sampling and interrupt-safe buffering
- Designing a simple framing and checksum protocol
- Fault handling: sensor timeouts, bus errors, buffer overflow
- Measuring timing with a logic analyser or a GPIO toggle

## Spec

**Device behaviour**

- Sample the sensor every 100 ms, driven by a hardware timer, with jitter you measure.
- Store samples in a ring buffer of 256 entries. Writes from the timer or interrupt context must not block.
- A main loop drains the buffer and sends frames over UART at a baud rate you choose.
- Frame format: `0xAA | length (1 byte) | sequence (2 bytes) | timestamp ms (4 bytes) | payload | CRC-16`. Document byte order.
- On sensor error, send a fault frame with a code, and retry with backoff. After 5 consecutive failures, enter a safe state and blink an error pattern.
- If the buffer overflows, drop the oldest sample and increment a counter reported in the next frame.
- A watchdog resets the device if the main loop stalls for more than 2 seconds.

**Host tool** (any language) reads the serial port, resyncs after corrupt bytes, validates the CRC, detects sequence gaps, and writes a CSV.

**Code structure:** a hardware abstraction layer (HAL) interface for the sensor, timer and UART. The framing, ring buffer, retry logic and state machine are pure code with no hardware calls, and are unit tested on the host.

Non-goals: wireless, low-power optimisation, an RTOS.

## Milestones

1. **Bring-up (3 hours):** toolchain, blink, read the sensor once, print over serial.
2. **Pure logic with tests (4 hours):** ring buffer, framing, CRC and state machine tested on the host, including overflow and corrupt frames.
3. **Timing and integration (4 hours):** timer sampling, drain loop, host decoder. Measure jitter.
4. **Faults and ship (5 hours):** disconnect-the-sensor test, watchdog test, README with wiring diagram, short demo video, proof card.

## Acceptance criteria

- [ ] Host unit tests (at least 20) run with one command without any hardware attached.
- [ ] A test feeds the ring buffer 1,000 pushes with a slow consumer and asserts the overflow counter and that the newest data is retained.
- [ ] The decoder resyncs correctly on a stream that contains random garbage bytes between valid frames (test).
- [ ] Measured sampling period is 100 ms with jitter documented (min, max, method).
- [ ] Unplugging the sensor produces a fault frame within 1 second and the recovery after replugging is shown in logs.
- [ ] Forcing a main loop stall triggers a watchdog reset, demonstrated in the demo video.
- [ ] The host CSV shows no sequence gaps over a 30 minute run, or each gap is explained.
- [ ] README includes the pinout, wiring diagram, frame spec and build and flash commands.

## Stretch goals

- Measure worst-case interrupt latency
- Add a bootloader-friendly firmware version field
- Static analysis with a safety-oriented rule set
- Port the same logic to a second board

## Rubric

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Prints readings | Timed sampling, framing and faults behave per spec | Verified under injected corruption and long runs |
| Quality and tests | Hardware-only checks | 20 or more host tests, HAL separated | Fuzzed decoder, static analysis clean |
| Operability and docs | Builds on your machine | Wiring, spec and flash steps reproducible | Includes CI building the firmware and running host tests |
| Judgment and honesty | No timing data | Jitter and limits measured | Notes on what hardware testing could not cover |

## Proof to publish

- Jitter measurement with how you captured it
- The fault test video or log
- The most painful bug (for example a data race or endianness), with the test that now covers it

## Starter links

- Your board vendor's reference manual and HAL documentation
- A host-side unit testing framework for C or Rust
- CRC-16 variants overview, and pick one by name
- A logic analyser or open source signal capture tool documentation
