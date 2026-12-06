---
title: Seven Verilog Coding Mistakes That Compile Fine and Fail in Hardware
slug: verilog-coding-mistakes
keyword: verilog mistakes
hook: Your code compiles. That means nothing.
cta: Save this and check your last RTL block against all seven.
tags: verilog, rtl, coding, synthesis, interview
date: 2026-12-22
---

## Key takeaways

- Most Verilog bugs are legal code that describes the wrong hardware
- Incomplete assignments in combinational blocks create unintended latches
- Blocking assignments in clocked logic cause races and simulation and synthesis mismatches
- Missing signals in a sensitivity list make simulation differ from the synthesised circuit
- Width mismatches silently truncate or extend values
- Lint tools catch most of these before simulation does

## 1. Unintended latches

If an if statement or a case statement in a combinational block does not assign the output on every
path, the synthesiser must remember the old value, so it infers a latch. Always assign a default at the
top of the block and cover every case branch.

## 2. Wrong assignment type

Use non-blocking assignments for sequential logic and blocking assignments for combinational logic.
Using blocking assignments in a clocked block creates race conditions between flops, and the simulation
result then depends on event ordering.

## 3. Incomplete sensitivity lists

In an old-style combinational always block, a signal missing from the list means simulation does not
re-evaluate when it changes, while the synthesised hardware does. The result is a mismatch you only see
after synthesis. Use the star form to include everything automatically.

## 4. Width mismatches

Assigning a 9-bit result to an 8-bit signal drops the top bit silently. Comparing signed and unsigned
values changes the meaning of the result. Declare widths explicitly and enable the width warnings.

## 5. Multiple drivers

Assigning the same signal from two always blocks gives a conflict in hardware. The synthesiser may
error, or it may produce a bus fight. Each signal should have a single driver.

## 6. Missing reset values

A register with no reset starts in an unknown state. Simulation shows X for a while, but real silicon
powers up to an arbitrary value. Reset every state element that affects control.

## 7. Using non-synthesisable constructs

Delays, initial blocks and real numbers are fine in a testbench, and many are ignored or rejected in
synthesis. If your RTL depends on a delay, it will not behave the same in the netlist.

## How to answer in an interview

Say this:

"The mistakes I watch for are unintended latches from incomplete assignments, blocking assignments in
clocked logic, incomplete sensitivity lists, width mismatches, multiple drivers, missing resets and
non-synthesisable constructs. I run lint early and compare RTL and gate-level simulation to catch the
rest."

## What to do next

Run a lint tool on one of your own modules and count how many of these seven it flags. Fix them before
touching anything else.
