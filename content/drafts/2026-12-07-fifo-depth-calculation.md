---
title: FIFO Depth Calculation - The Formula Interviewers Expect
slug: fifo-depth-calculation
keyword: fifo depth calculation
hook: Most candidates can draw a FIFO. Far fewer can size it.
cta: Save this. It turns a hand-wave into a number.
tags: fifo, cdc, buffer, interview, rtl
date: 2026-12-07
---

## Key takeaways

- FIFO depth is set by the burst you must absorb, not by the average data rate
- For a single burst, depth is burst size minus what the reader drains during the burst
- If the writer is faster than the reader, the backlog grows every cycle
- In an asynchronous FIFO, depth must also cover the synchronizer latency
- Gray-coded pointers are used because only one bit changes per step
- The interview answer is a formula, a worked example, and the assumptions

## Start with the actual question

A FIFO is a shock absorber. It exists because the writer and reader do not always run at the same rate, or because they are in different clock domains and cannot pause each other.

So the first question is never "what depth?" It is "what is the worst burst, and how fast can the reader drain it while the burst is happening?"

If you skip that question, any number you give is a guess.

## The formula for a single burst

Suppose the writer sends **B** words back to back. The reader consumes **R** words per unit time, and the burst lasts **T** time units. The number of words the reader removes during the burst is R × T.

The backlog at the end of the burst is:

**depth = B - (R × T)**

If the writer sends one word per cycle and the reader drains one word every N cycles, the reader removes B / N words during a burst of B cycles, so:

**depth = B - (B / N) = B × (1 - 1/N)**

If the reader keeps up with the writer (N = 1), the backlog is zero and you only need a small margin.

That is the number the FIFO must hold without overflowing. Add margin for latency and for the fact that real traffic is not perfectly regular.

## A worked example

A sensor writes 64 words in a burst. The downstream block can accept one word every two cycles. The burst arrives in 64 consecutive cycles.

The reader drains 64 / 2 = 32 words during the burst. The backlog is 64 - 32 = 32 words.

So a depth of 32 is the minimum. In practice you round up to the next power of two, or add a small margin, because the reader may not start immediately. A depth of 32 or 64 is defensible; a depth of 8 is not.

## Asynchronous FIFO: add the synchronizer latency

In an async FIFO, the write pointer must cross into the read domain and the read pointer must cross into the write domain. Each crossing costs at least two clock cycles for the synchronizer.

That latency means the full and empty flags are conservative: the FIFO may look fuller or emptier than it really is. The depth calculation must include that uncertainty, usually by adding the synchronizer stages to the effective burst or by keeping a safety margin.

This is also why async FIFOs use gray-coded pointers. A binary pointer can change several bits at once, and a synchronizer can capture a mixture of old and new bits. Gray code changes one bit per increment, so the captured value is either the old pointer or the new one, never an invalid combination.

## Common mistakes

- Sizing for the average rate instead of the worst burst
- Forgetting that the reader also needs cycles to react
- Using a binary pointer across a clock domain
- Assuming the writer can be paused when it cannot
- Forgetting that the full and empty flags are delayed by synchronization

## How to answer in an interview

Say this:

"First I find the worst-case burst and the reader's drain rate during that burst. Then depth is burst size minus what the reader removes, plus margin for latency. For an async FIFO I add the synchronizer latency, and I use gray-coded pointers so only one bit crosses at a time."

Then plug in the numbers from the question and state your assumptions out loud. Interviewers care more about the assumptions than the final integer.

## What to do next

Take a design with a producer and a consumer and write down the burst length, the drain rate, and the clock relationship. If you can produce a depth and defend it, you have the answer.
