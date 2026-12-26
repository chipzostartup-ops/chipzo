---
title: MOSFET Operating Regions - Cut-Off, Linear and Saturation
slug: mosfet-operating-regions
keyword: mosfet operating regions
hook: Every digital gate is a transistor moving between these three regions.
cta: Save this for your next interview.
tags: cmos, vlsi-basics, interview
date: 2027-01-24
---

## Key takeaways

- Cut-off: gate voltage is below threshold and the device is off
- Linear: the channel behaves like a resistor
- Saturation: the channel pinches off and current depends weakly on drain voltage
- Conditions below are for an NMOS with the simple long channel model

## Conditions

- Cut-off: Vgs < Vth
- Linear: Vgs >= Vth and Vds < Vgs - Vth
- Saturation: Vgs >= Vth and Vds >= Vgs - Vth

## In real short channel devices

Current in saturation still rises with Vds because of channel length modulation, velocity saturation makes current grow less than the square law, and a small leakage current flows even in cut-off.

## In an inverter

When the input switches, each transistor passes through these regions, and for a short time both conduct. That creates short circuit power.

## Example scenario

**This is an illustrative example, not a real person's story.**

In an interview a fresher is given Vgs of 1.0 V, Vth of 0.4 V and Vds of 0.3 V. Vgs minus Vth is 0.6 V and Vds is smaller, so the device is in the linear region.

## Interview answer

"I compare Vgs with Vth to see if the device is on, then Vds with Vgs minus Vth to separate linear from saturation."

## Related reading

- [Dynamic vs Leakage Power - Where the Watts Actually Go](https://chipzovlsi.blogspot.com/2026/12/dynamic-vs-leakage-power-where-watts.html)
- [What Is a Standard Cell and Why Every Chip Is Built From a Library of Them](https://chipzovlsi.blogspot.com/2026/12/what-is-standard-cell-and-why-every.html)
