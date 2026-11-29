---
title: Metastability - Why One Flip-Flop Is Never Enough
slug: metastability-synchronizer
keyword: metastability synchronizer
hook: A flip-flop sampling an asynchronous signal can sit between 0 and 1. That is not a bug in the flop. It is physics.
cta: Save this before your next CDC or timing interview.
tags: metastability, cdc, synchronizer, flip-flop, interview
date: 2026-12-06
---

## Key takeaways

- Metastability happens when a flip-flop samples a signal that changes inside its setup-hold window
- The output can oscillate or settle to an unknown level for an unbounded time
- A second flip-flop does not eliminate metastability; it gives the first one time to settle
- MTBF improves exponentially with the settling time you allow
- Two flops are enough for a single-bit control signal, not for a multi-bit bus
- Multi-bit data needs a handshake, a gray-coded pointer, or an async FIFO

## What metastability actually is

A flip-flop is a bistable circuit. It wants to be at 0 or 1, and it has two stable states. When the input changes too close to the clock edge, the internal nodes are pushed to a point where neither state wins. The flop can hover, oscillate, or settle slowly.

This is not a manufacturing defect. Every flop has a setup and hold window, and every asynchronous input will eventually violate it. The question is not whether it happens, but how often and what you do about it.

## Why the first flop is allowed to fail

The standard two-flop synchronizer does not stop the first flop from going metastable. It accepts that it will.

The first flop samples the asynchronous signal and may go metastable. The second flop waits one full clock cycle before sampling that output. If the first flop has settled by then, the second flop sees a clean 0 or 1. If it has not, the metastability propagates, but the probability drops exponentially with the extra settling time.

That is why the first flop is sometimes called the "sacrificial" flop. Its job is to take the hit.

## MTBF is the number that matters

Mean time between failures is the average time between metastability events that escape the synchronizer. It depends on the clock frequency, the data toggle rate, and the settling time allowed.

More settling time means a much larger MTBF. That is why a third flop is sometimes added on very fast clocks or very high-reliability designs. It is not superstition; it is buying another exponent.

In an interview, say that two flops are the default, and that the number of stages is chosen from an MTBF calculation, not from habit.

## When two flops are not enough

Two flops synchronize **one bit**. They do not synchronize a bus.

If a multi-bit value changes asynchronously, different bits can be captured on different cycles. The receiving logic can see a value that never existed, such as a counter jumping from 7 to 0 through an invalid state. A second flop per bit does not fix that, because the bits are still sampled independently.

The fixes are:

- A handshake, where the sender holds the data stable until the receiver acknowledges
- A gray-coded pointer, where only one bit changes per step
- An asynchronous FIFO, which is the standard solution for streaming data between clock domains

## How to answer in an interview

Say this:

"Metastability is when a flop samples a signal inside its setup-hold window and its output stays uncertain. A two-flop synchronizer does not prevent it; it gives the first flop a full cycle to settle, which raises MTBF exponentially. For a single bit that is usually enough. For a bus, I would use a handshake or an async FIFO, because independent bit synchronization can produce invalid data."

Then mention that the synchronizer must be placed close together and that the first flop's output should not fan out to combinational logic.

## What to do next

Take any design you have written and find every signal that crosses a clock domain. For each one, write down whether it is a single bit or a bus, and which of the three fixes applies. If you cannot answer, that is the gap the interviewer will find.
