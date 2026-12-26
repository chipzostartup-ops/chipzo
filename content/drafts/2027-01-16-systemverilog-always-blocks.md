---
title: always_comb, always_ff and always_latch - Say What You Mean in SystemVerilog
slug: systemverilog-always-blocks
keyword: always_comb vs always_ff
hook: Three keywords that let the tool catch a mistake before silicon does.
cta: Save this for your next interview.
tags: rtl, verilog, interview
date: 2027-01-16
---

## Key takeaways

- `always_comb` describes combinational logic
- `always_ff` describes flip-flops
- `always_latch` describes intentional latches
- Tools can warn when the code does not match the keyword

## Why not plain always

Plain `always` can describe anything, so the tool cannot know your intent. A missing signal in a sensitivity list can make simulation differ from hardware.

## What always_comb adds

It infers the sensitivity list, including signals read inside called functions. It runs once at time zero. A variable written there must not be written by another process.

## Rules that go with them

Use non-blocking assignments `<=` in `always_ff` and blocking assignments `=` in `always_comb`. Do not mix both for one signal.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher writes a sensitivity list by hand and forgets one signal. Simulation and hardware disagree. Switching to always_comb removes the list and the mistake with it.

## Interview answer

"These keywords declare design intent, so lint and synthesis can flag latches or wrong sensitivity. always_comb also evaluates at time zero, unlike always @(*)."

## Related reading

- [Seven Verilog Coding Mistakes That Compile Fine and Fail in Hardware](https://chipzovlsi.blogspot.com/2026/12/seven-verilog-coding-mistakes-that.html)
- [Latch vs Flip-Flop — Why "A Latch Is Just a Bad Flip-Flop" Fails Interviews](https://chipzovlsi.blogspot.com/2026/11/latch-vs-flip-flop-why-latch-is-just.html)
