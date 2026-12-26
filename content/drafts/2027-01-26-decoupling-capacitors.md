---
title: Decoupling Capacitors - The Local Charge Store Inside a Chip
slug: decoupling-capacitors
keyword: decoupling capacitors
hook: When thousands of cells switch at once, the supply cannot answer instantly.
cta: Save this for your next interview.
tags: physical-design, low-power, interview
date: 2027-01-26
---

## Key takeaways

- Switching cells draw current in short, sharp bursts
- A decap cell is a capacitor between VDD and VSS that supplies charge nearby
- It reduces dynamic IR drop
- It costs area and adds leakage

## The problem

The power pads are far from the logic, and the path to them has resistance and inductance. When many gates switch together, the voltage at those gates dips for a moment. Cells with less voltage are slower, so timing that looked safe can fail.

## What a decap does

A decap holds charge close to the switching cells. During the burst it gives up some of that charge, and it recharges when the area is quiet. The dip gets smaller.

## Where they go

Tools place decap cells near heavy switching areas, such as clock buffers, and often use them as part of filler insertion in empty sites.

## The cost

Decaps built from transistor gates leak current. Filling every empty site with them raises leakage, so place them where power analysis shows a need.

## Example scenario

**This is an illustrative example, not a real person's story.**

A power report shows a dynamic IR drop hotspot beside a group of large clock buffers. The engineer adds decaps around them, spreads the buffers a little and reruns the analysis to confirm the drop is within the limit.

## Interview answer

"A decap is a local charge reservoir between power and ground. It reduces dynamic IR drop when cells switch together, at the cost of area and leakage."

## Related reading

- [Clock Skew vs Clock Jitter](https://chipzovlsi.blogspot.com/2026/11/clock-skew-vs-clock-jitter-difference.html)
- [The ASIC Design Flow](https://chipzovlsi.blogspot.com/2026/11/the-asic-design-flow-and-which-stage.html)
