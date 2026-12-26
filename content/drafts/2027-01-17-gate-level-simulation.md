---
title: Gate-Level Simulation - Why Teams Still Run It After STA and LEC
slug: gate-level-simulation
keyword: gate level simulation
hook: It is slow and painful to debug, and it still finds bugs.
cta: Save this for your next interview.
tags: verification, timing, asic, interview
date: 2027-01-17
---

## Key takeaways

- Gate-level simulation runs the netlist instead of RTL
- It can be run with zero delay or with annotated delays from an SDF file
- It checks reset, initialization and test modes
- It is not a replacement for STA

## What it catches

Registers that are never reset can look fine in RTL because of optimistic X handling, but spread unknowns in gates. It can also expose wrong timing exceptions and problems in scan or power-up sequences.

## X optimism

In RTL, an `if` with an unknown condition takes the else branch. Real hardware could do either. Gates show the unknown, which is closer to the truth but sometimes too pessimistic.

## Keep it small

Run a focused set of tests: reset, boot, clock switching and low power entry and exit. Running the full regression is usually too slow.

## Example scenario

**This is an illustrative example, not a real person's story.**

RTL tests pass, but the netlist simulation shows unknown values after reset. A fresher traces them to a register that was never reset and fed control logic.

## Interview answer

"STA covers timing and LEC covers function, but GLS checks initialization, X behaviour and sequences that depend on both."

## Related reading

- [Functional Coverage vs Code Coverage](https://chipzovlsi.blogspot.com/2026/12/functional-coverage-vs-code-coverage.html)
- [SystemVerilog Assertions - Immediate vs Concurrent in Plain English](https://chipzovlsi.blogspot.com/2026/12/systemverilog-assertions-immediate-vs.html)
