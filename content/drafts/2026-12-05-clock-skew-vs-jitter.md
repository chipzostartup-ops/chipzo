---
title: Clock Skew vs Clock Jitter - The Difference Interviewers Listen For
slug: clock-skew-vs-jitter
keyword: clock skew vs jitter
hook: Skew is the same clock arriving at different times. Jitter is the same clock arriving at the wrong time.
cta: Save this. It is the fastest way to sound like you have actually closed timing.
tags: clock, skew, jitter, timing, sta, interview
date: 2026-12-05
---

## Key takeaways

- Skew is a spatial difference: two flip-flops see the same clock edge at different times
- Jitter is a temporal difference: one clock edge moves from cycle to cycle
- Skew is largely predictable and can be designed around; jitter is statistical and always eats margin
- Useful skew deliberately delays a clock to fix setup or hold, but it can break the next path
- Both appear in the timing equations, but skew pushes setup and hold in opposite directions, while jitter eats margin from both
- The interview answer is one sentence plus one waveform

## One sentence that separates them

Skew is about **where** the clock arrives. Jitter is about **when** it arrives.

If two flip-flops are fed by the same clock and the clock reaches one of them 80 ps later, that is skew. If the clock edge at one flip-flop moves 20 ps earlier on one cycle and 20 ps later on the next, that is jitter.

The distinction matters because you fix them differently. Skew is a physical layout property: clock tree balance, buffer insertion, wire length. Jitter comes from the clock source and the analog behaviour of the PLL, and you cannot route it away.

## What skew does to setup and hold

For a launch flop and a capture flop, skew changes the effective clock period.

If the capture clock arrives **late**, the data has more time to arrive before the capture edge. That helps setup, but data launched at the same edge can now race through and corrupt the value being captured. That hurts hold. If the capture clock arrives **early**, the data has less time to arrive. That hurts setup, and it helps hold.

So the same skew can be good for one check and bad for the other. This is why "is skew bad?" is a bad interview answer. The correct answer is: it depends on which edge and which path.

## What jitter does to the same equations

Jitter reduces the available timing window from both sides.

For setup, the capture edge can arrive early, so you subtract jitter from the period. For hold, the capture edge can arrive late, so you add jitter to the hold requirement. That is why a clock with poor jitter can pass functional simulation and still fail silicon.

In a timing report, jitter usually appears as an uncertainty term. It is not a routing problem, and no amount of placement will remove it.

## Useful skew, and when it bites back

Useful skew is intentional. If a path is failing setup, you can delay the capture clock slightly so the data has more time. If a path is failing hold, you can delay the launch clock instead.

The trap is that the same clock net feeds many flops. Delaying it to fix one path can steal margin from another, or create a hold violation on a short path you were not looking at. Useful skew is a global optimisation, not a local patch.

A good interview answer mentions that useful skew must be validated across all paths sharing that clock, and that it usually needs a hold fix somewhere else.

## How to answer in an interview

Say this:

"Skew is a spatial difference in clock arrival between flops. Jitter is a temporal variation of the same edge over time. Skew can be predicted and sometimes used deliberately; jitter is statistical and always reduces margin. In timing, late capture skew helps setup but hurts hold, and early capture skew hurts setup but helps hold, while jitter is subtracted for setup and added for hold."

Then draw two flops, one clock tree with a delay difference, and a second waveform where the edge wobbles. That is enough to show you understand it.

## What to do next

Open a timing report and find the clock uncertainty line. Identify how much of it is jitter and how much is skew. Then pick one path and ask what would happen to setup and hold if you moved the capture clock by 50 ps.

If you can answer that without guessing, you are ready for the question.
