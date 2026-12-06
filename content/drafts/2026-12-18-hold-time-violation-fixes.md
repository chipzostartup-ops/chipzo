---
title: Hold Time Violations - Why Frequency Cannot Save You and How to Actually Fix Them
slug: hold-time-violation-fixes
keyword: hold time violation
hook: A setup violation can be fixed by slowing the clock. A hold violation cannot, and that is why it ends up in silicon.
cta: Save this before your next timing signoff review.
tags: sta, timing, hold, physical-design, interview
date: 2026-12-18
---

## Key takeaways

- A hold violation means data changes too soon after the capture edge, so the old value is overwritten
- Hold slack does not depend on clock period, so a slower clock never repairs it
- The standard fix is inserting delay buffers on the short data path
- Hold is checked at the fast corner, because fast silicon makes short paths even shorter
- Fix hold after CTS, since skew changes the numbers and early buffers get wasted
- Over-fixing hold costs area, power and often creates new setup violations

## What a hold violation really is

Hold is a race between two things on the same clock edge: the capture flop closing its window, and the new
data arriving from the launch flop. If the new data wins by too much, it corrupts the value the capture
flop was supposed to keep.

The check is: launch clock delay plus clock-to-Q plus the shortest data path must be greater than capture
clock delay plus the hold requirement. Notice that the clock period appears nowhere in that sentence.

## Why you cannot slow the clock down

Setup compares the data path against one full clock period, so a longer period gives more room. Hold
compares data against the same edge it launched on. Both ends of the race move with the period, so the
margin stays the same. A chip with a hold violation fails at every frequency, including a very slow one.

This is also why hold bugs are the dangerous ones. A setup failure can ship as a lower-bin part. A hold
failure ships as a dead chip.

## How hold gets fixed

The default tool is delay insertion. The router or the ECO engine places buffers or delay cells on the
violating path until the data arrives late enough.

Other options exist:

- **Resize or swap cells** on the short path to slower variants, often higher Vt
- **Add skew deliberately** by delaying the launch clock or pulling the capture clock earlier, which adds hold margin here and takes margin from neighbouring paths on the same flops
- **Rewire the path** so the data goes through more logic, when the design allows it

Always fix hold after clock tree synthesis. Before CTS the clocks are ideal, so the tool would insert
buffers against numbers that are about to change.

## Where the cost shows up

Every hold buffer is area and leakage. A design with thousands of hold fixes can grow several percent.
Worse, the buffer you add to the short path may also lengthen a path that was already tight on setup,
so you trade one violation for another.

Hold also depends on the corner. It is signed off at the fast process corner with high voltage and low
temperature, because that is when the short paths are shortest. Fixing hold only at the slow corner is
a common reason chips come back from the fab dead.

## How to answer in an interview

Say this:

"Hold is a race between new data and the capture edge, and its margin does not depend on clock period,
so slowing the clock does not help. I fix it by inserting delay cells on the short path after CTS,
checked at the fast corner, and I watch that the added delay does not break setup on the same path."

## What to do next

Take a two-flop path with a clock skew of 200 ps and write down the hold equation. Change the clock
period and watch the slack stay identical. That single experiment is the whole interview answer.
