---
title: JTAG and Boundary Scan - Testing a Chip Through Four Wires
slug: jtag-boundary-scan
keyword: jtag boundary scan
hook: A tiny standard port lets you test board connections and reach inside the chip.
cta: Save this for your next interview.
tags: dft, scan, testing, interview
date: 2027-01-13
---

## Key takeaways

- JTAG is standardised as IEEE 1149.1
- Required signals are TCK, TMS, TDI and TDO, with TRST optional
- A state machine called the TAP controller is driven by TMS
- Boundary scan cells sit between the pins and the core

## What boundary scan does

On a board, solder joints are hard to probe. With the EXTEST instruction, one chip drives a value on its pins and the neighbouring chip captures it, so opens and shorts are found without test probes.

## Registers

The instruction register selects what happens. Data registers include the boundary register, a one bit bypass register and usually an identification register.

## Other uses

Programming FPGAs and flash, on-chip debug and access to internal test logic.

## Example scenario

**This is an illustrative example, not a real person's story.**

A new board does not boot and the fault could be a solder joint. Using boundary scan, an engineer drives a pin on one chip and reads it on the next, and finds the open without probing.

## Interview answer

"JTAG gives serial access through a TAP controller. Boundary scan uses it to test board interconnect and it is also used for debug and programming."

## Related reading

- [Stuck-At vs Transition Faults - What Scan Tests Actually Look For](https://chipzovlsi.blogspot.com/2026/12/stuck-at-vs-transition-faults-what-scan.html)
- [DFT, Scan Chains and ATPG - What a Fresher Should Actually Know](https://chipzovlsi.blogspot.com/2026/12/dft-scan-chains-and-atpg-what-fresher.html)
