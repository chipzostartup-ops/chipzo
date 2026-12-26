---
title: Time Borrowing - How Latches Let a Slow Stage Use the Next Stage's Time
slug: time-borrowing-latches
keyword: time borrowing in latches
hook: With flip-flops every stage gets exactly one cycle. Latches can be more flexible.
cta: Save this for your next interview.
tags: sta, timing, interview
date: 2026-12-28
---

## Key takeaways

- A latch is transparent while its enable is active
- Data arriving during that window still passes through
- The extra time used is borrowed from the next stage
- The next stage must have enough slack to repay it

## The idea

A flip-flop samples at one edge. Data that misses the edge fails. A latch stays open for a phase of the clock, so data that arrives a little after the latch opens still propagates.

## Limits

The maximum borrow is roughly the transparent window minus the latch setup time. If a stage borrows 1 ns, the following stage has 1 ns less. Borrowing does not create time, it moves it.

## Why designs still prefer flip-flops

Latch timing is harder to analyse and to test. Unintended latches from incomplete RTL are a common bug. Latches appear on purpose in high performance datapaths and inside clock gating cells.

## Example scenario

**This is an illustrative example, not a real person's story.**

In a latch based pipeline, stage one needs a little more than its window and borrows from stage two. A fresher checks only stage one and calls it fine. Stage two is now the failing path.

## Interview answer

"Time borrowing lets data arrive while the latch is transparent. The borrowed time comes out of the next stage, so the pipeline as a whole must still meet timing."

## Related reading

- [Setup Time Violations - Seven Fixes in the Order You Should Try Them](https://chipzovlsi.blogspot.com/2026/12/setup-time-violations-seven-fixes-in.html)
- [Hold Time Violations - Why Frequency Cannot Save You and How to Actually Fix Them](https://chipzovlsi.blogspot.com/2026/12/hold-time-violations-why-frequency.html)
