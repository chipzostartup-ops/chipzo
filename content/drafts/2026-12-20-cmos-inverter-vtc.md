---
title: The CMOS Inverter - Every Digital Circuit Is Built From This One Idea
slug: cmos-inverter-vtc
keyword: cmos inverter working
hook: If you can explain why a CMOS inverter draws almost no power when idle, you understand half of digital design.
cta: Save this for the fundamentals round of your interview.
tags: cmos, fundamentals, vlsi, analog, interview
date: 2026-12-20
---

## Key takeaways

- A CMOS inverter is one PMOS pull-up and one NMOS pull-down sharing an input and an output
- For a stable input one transistor is off, so there is no direct path from supply to ground
- Power is mostly used during switching, which is why dynamic power scales with frequency
- The voltage transfer curve has a sharp transition around half the supply
- Noise margins tell you how much noise a logic level can tolerate
- Sizing the PMOS wider than the NMOS balances rise and fall times

## How it works

The input drives the gates of both transistors. The PMOS connects the output to the supply and the NMOS
connects it to ground.

When the input is low, the PMOS conducts and the NMOS is off, so the output is pulled to the supply and
reads high. When the input is high, the NMOS conducts and the PMOS is off, so the output is pulled to
ground and reads low.

In both steady states one transistor is off and breaks the path between supply and ground. That is why
the idle power is tiny, limited to leakage.

## Where the power goes

Power appears at the switching moment. During the transition both transistors are briefly partly on, and
a **short-circuit current** flows. The output capacitance also has to be charged and discharged. The
supply pays C times V squared each time the output rises, and all of it ends up as heat over the full rise and fall.

That is the basis of the dynamic power formula: activity factor times capacitance times voltage squared
times frequency. It is why lowering voltage is the strongest power lever, since it appears squared.

## The transfer curve

Plot output voltage against input voltage and you get an S-shaped **voltage transfer curve**. At low
input the output is near the supply, at high input it is near ground, and in between it falls steeply.

The input at which output equals input is the **switching threshold**. For a balanced inverter it sits
near half the supply. The steepness of the middle section is the gain, and a high gain gives a sharp,
clean digital edge.

## Noise margins

Noise margin high and noise margin low measure how far a valid output level can be disturbed before the
next gate misreads it. They come from the points on the curve where the gain equals minus one. Larger
margins mean a more robust circuit.

## Sizing

Holes are slower than electrons, so a PMOS of the same width pulls up more slowly than an NMOS pulls
down. Making the PMOS roughly two to three times wider balances the rise and fall delays and centres
the switching threshold.

## How to answer in an interview

Say this:

"A CMOS inverter is a PMOS pull-up and NMOS pull-down. In steady state one is off, so there is no static
path and idle power is leakage only. Power is spent during switching through charging capacitance and a
brief short-circuit current. The transfer curve gives the threshold and noise margins, and I widen the PMOS
to balance rise and fall."

## What to do next

Sketch the voltage transfer curve from memory and mark the switching threshold. Then shift it by making
the PMOS narrower, and note which way the curve moves.
