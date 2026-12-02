---
title: Clock Gating - The Cheapest Power Saving and the One Glitch That Ruins It
slug: clock-gating
keyword: clock gating technique
hook: The clock is often the biggest power consumer on the chip, and the easiest one to switch off.
cta: Save this, because clock gating comes up in almost every low power interview.
tags: low-power, clock-gating, rtl, vlsi, interview
date: 2026-12-19
---

## Key takeaways

- The clock toggles every cycle and drives a large load, so it burns a large share of dynamic power
- Clock gating stops the clock to registers that do not need to update
- A plain AND gate on the clock can glitch, so real designs use a latch-based integrated clock gate
- The latch holds the enable stable while the clock is high
- Tools can insert gates automatically from enable conditions in the RTL
- Gating moves timing checks onto the enable path, which needs care in CTS

## Why gate the clock

Dynamic power is proportional to switching activity times capacitance times voltage squared times
frequency. A flop that is not changing still sees a clock edge every cycle, and the clock pin
capacitance charges and discharges for nothing.

If a block is idle, turning its clock off saves that power in the flops and in the clock tree feeding
them. It is usually the largest single saving available at the RTL level.

## The naive gate and its glitch

The obvious circuit is an AND of the clock and an enable. It works if the enable only changes while the
clock is low. If it changes while the clock is high, the output gets a partial pulse, which is a glitch
that can clock a register at the wrong time.

Enable signals come from logic launched by the same clock, so they do change shortly after a rising
edge, while the clock is high. The naive gate is therefore dangerous in practice.

## The integrated clock gate

The fix is a latch that is transparent while the clock is low. The enable passes through when it is safe
and is held steady while the clock is high, so the AND output cannot glitch.

This pairing of latch and AND is the **integrated clock gating cell**, and libraries provide it as a
single characterised cell with timing checks built in.

## What it does to the flow

Synthesis tools can infer gating from a register that has an enable condition in the RTL. That is the
easy route and you should use it before hand-instantiating cells.

CTS has to balance the clock tree through the gate, because the gate sits inside the tree and adds
delay. A gate placed too close to the root gates a large subtree but is hard to time. A gate placed close
to the leaves is easy to time but saves less.

Finally the enable signal needs its own setup check against the gate, which is a new timing path to
close.

## How to answer in an interview

Say this:

"Clock gating stops the clock to idle registers to save dynamic power. A plain AND gate can glitch
because the enable changes while the clock is high, so I use a latch-based integrated clock gate that
holds the enable steady. I let synthesis infer it from register enables and make sure CTS balances the
tree through the gate."

## What to do next

Draw the waveform of an AND gate with an enable that rises mid-pulse. Then add the latch and redraw it.
The glitch disappears, and you will not forget why.
