---
title: Dynamic vs Leakage Power - Where the Watts Actually Go
slug: dynamic-vs-leakage-power
keyword: dynamic vs leakage power
hook: Dynamic power is the cost of switching. Leakage is the cost of existing.
cta: Save this. Power questions are becoming as common as timing questions.
tags: power, low-power, cmos, asic, interview
date: 2026-12-11
---

## Key takeaways

- Dynamic power is consumed when transistors switch; leakage is consumed while they sit still
- Dynamic power scales with activity, capacitance and the square of supply voltage
- Leakage rises steeply as threshold voltage drops and as temperature rises
- Clock gating cuts dynamic power; power gating cuts leakage
- Multi-Vt libraries trade speed for leakage
- At advanced nodes, leakage is no longer a rounding error

## The two buckets

Total power is dynamic plus leakage. They have different causes and different fixes, which is why interviewers ask you to separate them.

**Dynamic power** is the energy used to charge and discharge capacitance when a node changes state. It also includes short-circuit current, which flows briefly when both the pull-up and pull-down are on during a transition.

**Leakage power** is current that flows even when the circuit is idle. It comes from subthreshold conduction, gate oxide tunnelling, and reverse-biased junctions.

## The dynamic power equation

The familiar form is:

**P_dynamic = α × C × V² × f**

- α is the switching activity factor
- C is the switched capacitance
- V is the supply voltage
- f is the clock frequency

The square on voltage is why lowering the supply is the most effective single lever. It is also why voltage scaling changes timing: lower voltage means slower transistors.

Activity factor matters because a node that never toggles consumes no dynamic power, even if it is large. That is the insight behind clock gating.

## Clock gating

The clock tree is usually the largest dynamic power consumer because it switches every cycle across the whole chip.

Clock gating inserts a gate on the clock to a block that is idle. When the block is not needed, the clock stops, activity goes to zero, and the dynamic power for that block collapses.

The trade-off is complexity: the gating logic must be glitch-free, and the enable must be timed correctly. A bad clock gate creates a narrow clock pulse and a functional bug.

## Leakage

Leakage is the current that flows when the transistor is off. The main components are:

- **Subthreshold leakage**: current between source and drain when the gate is below threshold
- **Gate oxide leakage**: tunnelling through a thin gate dielectric
- **Junction leakage**: reverse-biased source and drain junctions

Leakage increases as the threshold voltage is lowered to keep speed up at lower supply voltages. It also increases with temperature, which is why a hot chip can enter thermal runaway if the cooling is inadequate.

## Power gating and multi-Vt

**Power gating** cuts the supply to a block entirely, which removes leakage but loses state unless the block is designed to retain it. It is the standard fix for large idle blocks.

**Multi-Vt** uses high-threshold cells on non-critical paths and low-threshold cells on critical paths. High-Vt cells are slower but leak less. This is a library-level trade-off that synthesis and optimisation tools handle.

## How to answer in an interview

Say this:

"Dynamic power is switching power, roughly αCV²f, plus short-circuit current. Leakage is current while the circuit is idle, mainly subthreshold, gate oxide and junction leakage. I reduce dynamic power with clock gating and voltage scaling, and leakage with power gating and multi-Vt cells. At advanced nodes leakage is a first-order concern, not a rounding error."

Then mention the trade-offs: voltage scaling slows timing, power gating loses state, high-Vt cells cost speed.

## What to do next

Open a power report and find the split between dynamic and leakage. Then find the clock tree's share of dynamic power. If clock gating is not there, that is usually the first fix.
