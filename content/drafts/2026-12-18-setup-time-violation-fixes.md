---
title: Setup Time Violations - Seven Fixes in the Order You Should Try Them
slug: setup-time-violation-fixes
keyword: setup time violation
hook: Most engineers fix setup violations in the wrong order and pay for it in area and power.
cta: Save this ladder for your next timing closure sprint.
tags: sta, timing, setup, timing-closure, interview
date: 2026-12-18
---

## Key takeaways

- A setup violation means data arrives after the capture flop needed it, so the path is too slow
- Read the path first: is the delay in cells, in wires, or in clock skew
- Cheap fixes come first: sizing, Vt swapping and buffering
- Restructuring and pipelining cost design effort but win the most time
- Relaxing the clock is the last resort, because it changes the product
- Every speed-up fix spends power, so watch the trade

## Start by reading the path

Open the timing report and look at three columns: cell delay, wire delay and fanout. A path dominated by
one slow cell needs a different cure from a path dominated by a long wire.

Also check the clock side. Excess skew between launch and capture clocks can be the real cause, and then
no amount of data path tuning helps.

## The fix ladder

1. **Upsize the driver.** A stronger cell charges the load faster. This is cheap and local.
2. **Swap to a lower threshold voltage cell.** Low Vt cells are faster but leak more, so spend them only
   on critical paths.
3. **Buffer long nets.** A repeater breaks a long RC wire into shorter pieces and reduces delay that
   grows with length squared.
4. **Fix fanout.** Duplicate or split a driver that feeds too many loads.
5. **Use useful skew.** Delay the capture clock slightly to give the path more time, borrowing from the
   next stage that has slack.
6. **Restructure the logic.** Move late-arriving signals closer to the output, or flatten a deep chain.
7. **Pipeline.** Insert a register stage and accept one more cycle of latency.

## The trade you are always making

Faster cells burn more power and take more area. Low Vt is the clearest example: it fixes setup and
raises leakage across the whole chip if overused.

So the discipline is to fix the worst paths first, re-run timing, and stop when slack is zero or better.
Fixing everything to a large positive margin wastes power for nothing.

## When to stop and go back to RTL

If the same block fails on hundreds of paths, the problem is architectural. A long carry chain or a
badly placed multiplier will not yield to sizing. That is a signal to talk to the RTL owner, because a
one-line change there is worth more than a week of ECO.

Lastly, lowering the clock frequency fixes setup by definition. Treat it as the last option, because it
changes what you promised to sell.

## How to answer in an interview

Say this:

"I read the failing path to see whether cells, wires or skew dominate. Then I go from cheap to
expensive: upsize, swap Vt, buffer, fix fanout, use useful skew, restructure, and pipeline. I stop at
zero slack so I do not waste power, and I escalate to RTL if the whole block fails."

## What to do next

Pick any timing report you have seen and label each of its worst ten paths as cell-limited,
wire-limited or skew-limited. The pattern tells you which rung of the ladder to start on.
