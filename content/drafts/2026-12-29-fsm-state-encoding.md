---
title: FSM State Encoding - Binary, One-Hot and Gray Compared
slug: fsm-state-encoding
keyword: one hot vs binary encoding
hook: The same state machine can cost different area, speed and power depending on how states are numbered.
cta: Save this for your next interview.
tags: rtl, verilog, interview
date: 2026-12-29
---

## Key takeaways

- Binary encoding uses the fewest flip-flops
- One-hot uses one flip-flop per state and simpler decode logic
- Gray encoding changes one bit per step in a sequential order
- Synthesis tools may re-encode unless told otherwise

## Comparison

For 8 states, binary needs 3 flip-flops and one-hot needs 8. One-hot checks a single bit to know the state, so next-state logic is shallow and often faster. It is common on FPGAs, where flip-flops are plentiful.

Gray encoding reduces switching when the machine mostly moves in one order. It helps less when the machine branches freely.

## Safety

Unused codes are a risk. A one-hot machine has many illegal combinations. Add a default branch that returns to a safe state, and check that the tool does not optimise it away if safety matters.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher picks one-hot for an FPGA design with 20 states and reaches timing easily. Then an illegal state appears in a test with no default branch, and the machine stays stuck.

## Interview answer

"Binary for small area, one-hot for speed and simple decode, Gray for low switching in sequential flows. I also handle illegal states."

## Related reading

- [Blocking vs Non-Blocking in Verilog - The Race You Create Yourself](https://chipzovlsi.blogspot.com/2026/12/blocking-vs-non-blocking-in-verilog.html)
- [Seven Verilog Coding Mistakes That Compile Fine and Fail in Hardware](https://chipzovlsi.blogspot.com/2026/12/seven-verilog-coding-mistakes-that.html)
