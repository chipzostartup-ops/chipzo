---
title: Latch-Up in CMOS - The Hidden Path That Can Destroy a Chip
slug: cmos-latch-up
keyword: latch up in cmos
hook: CMOS structures contain a parasitic device nobody designed on purpose.
cta: Save this for your next interview.
tags: cmos, vlsi-basics, interview
date: 2027-01-18
---

## Key takeaways

- Latch-up is a low resistance path between VDD and ground
- It comes from parasitic PNP and NPN transistors that feed each other
- Once triggered it can persist until power is removed
- Layout rules and process choices prevent it

## How it happens

The wells and substrate form two bipolar transistors connected as a thyristor. A current injection, voltage overshoot on an input or a radiation strike can turn one on. It turns on the other, and the loop sustains itself.

## Prevention

- Well and substrate taps placed close together, using tap cells
- Guard rings around sensitive or high current devices
- Low resistance epitaxial substrates or SOI technology
- ESD and input protection structures

## Why physical designers care

Tap cells are inserted at a regular maximum spacing early in the flow, and DRC checks that rule.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher asks why the layout has small tap cells that do no logic. Removing them would save area, but DRC would fail, because they keep the wells and substrate tied and reduce latch-up risk.

## Interview answer

"Latch-up is the parasitic thyristor turning on and shorting the rails. We prevent it by lowering well and substrate resistance with taps and by using guard rings."

## Related reading

- [The CMOS Inverter - Every Digital Circuit Is Built From This One Idea](https://chipzovlsi.blogspot.com/2026/12/the-cmos-inverter-every-digital-circuit.html)
- [Dynamic vs Leakage Power - Where the Watts Actually Go](https://chipzovlsi.blogspot.com/2026/12/dynamic-vs-leakage-power-where-watts.html)
