# 13. UART command shell with host-tested drivers

| Field | Value |
|-------|-------|
| Level | L2 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | Embedded |
| Estimated hours | 10 |
| Prerequisites | Basic C or Rust, a microcontroller dev board with a USB serial connection, [01 CLI expense tracker](01-cli-expense-tracker.md) |

## Summary

Build a small command shell that runs on a microcontroller and talks over UART. You can read and set GPIO pins and query uptime from a terminal. The important part is the structure: the parser and ring buffer are plain portable code with unit tests running on your laptop, and only a thin layer touches hardware.

## What you'll learn

- Separating hardware access from logic so logic can be tested on a host
- A ring buffer for interrupt-driven receive
- Writing a line parser with bounded memory
- Host-side unit tests for embedded code
- Reading a datasheet or reference manual for the UART and GPIO registers

## Spec

The shell prompt is `> `. Commands end with a newline. Maximum line length is 64 bytes.

| Command | Behaviour |
|---------|-----------|
| `help` | Lists commands |
| `uptime` | Prints milliseconds since boot |
| `gpio set <pin> <0 or 1>` | Drives a pin |
| `gpio get <pin>` | Prints 0 or 1 |
| `echo <text>` | Prints the text back |

Worked example:

```
> gpio set 5 1
ok
> gpio get 5
1
> gpio set 99 1
error: pin out of range
> aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
error: line too long
```

Rules:

- Received bytes go into a ring buffer filled by the UART receive interrupt (or DMA). The main loop consumes them.
- No dynamic allocation after startup.
- The parser, ring buffer and command table live in a library with no hardware headers. A separate board layer provides `uart_write`, `gpio_write`, `gpio_read` and `millis`.
- Overflow of the ring buffer is counted and reported by a `stats` command, never silent.

Non-goals: command history, line editing, an RTOS.

## Milestones

1. **Host-first logic (3 hours):** ring buffer and parser with unit tests, running on your computer.
2. **Board layer (3 hours):** UART and GPIO working, shell reachable from a serial terminal.
3. **Interrupt receive and overflow handling (2 hours):** ring buffer driven by the interrupt, stress tested.
4. **Docs and proof card (2 hours).**

## Acceptance criteria

- [ ] A single documented command builds and runs the host unit tests with no hardware attached.
- [ ] Tests cover an empty line, a line of exactly 64 bytes, a line of 65 bytes, an unknown command and a bad pin number.
- [ ] The ring buffer has tests for wrap-around, full and empty states.
- [ ] The library directory includes no vendor or board header (checked by a script or by the build).
- [ ] Flashing the board and running the worked example in a serial terminal produces the documented output.
- [ ] Pasting 2000 characters rapidly into the terminal does not crash or hang the board, and `stats` reports any dropped bytes.
- [ ] The README states the baud rate, wiring, toolchain version and how to flash.
- [ ] A photo or terminal capture of the shell running on the real board is in the repo.

## Stretch goals

- Add a `crc` command that checksums a hex payload and test it against known vectors
- Use DMA for receive and compare CPU load
- Add line editing with backspace

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Commands work for normal input | Bad input and oversized lines handled | Overflow behaviour measured and reported honestly |
| Quality and tests | Tested only on the board | Logic tested on the host with edge cases | Host tests in CI, hardware layer kept thin and reviewed |
| Operability and docs | Builds on your machine | Wiring, baud and flashing documented | Another person flashed it from your README |
| Judgment and honesty | Hides dropped bytes | Reports limits found in stress testing | Explains what the host tests cannot prove about timing |

## Proof to publish

- A terminal capture of the worked example on real hardware
- The stress-test result: what you sent, what was dropped, what you changed
- The line count split between portable library and board layer
- One bug that only appeared on the board

## Starter links

- The reference manual and datasheet for your microcontroller
- A host-side unit test framework for C or Rust (verify it is maintained)
- Your vendor's or community's getting-started guide for your board
