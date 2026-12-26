---
title: Crosstalk - How a Neighbouring Wire Changes Your Timing
slug: crosstalk-signal-integrity
keyword: crosstalk in vlsi
hook: Two wires that are never connected can still disturb each other.
cta: Save this for your next interview.
tags: physical-design, sta, pnr, interview
date: 2027-01-03
---

## Key takeaways

- Crosstalk comes from coupling capacitance between nearby wires
- The switching wire is the aggressor, the affected wire is the victim
- It can cause extra delay or a noise glitch
- Spacing, shielding and driver sizing reduce it

## Delay effect

If the aggressor switches opposite to the victim at the same time, the victim sees more effective capacitance and slows down. That hurts setup. If both switch in the same direction, the victim speeds up, which can hurt hold.

## Noise effect

If the victim is quiet, a fast aggressor can create a glitch on it. On a clock or asynchronous reset, a large enough glitch can change state.

## Fixes

- Increase spacing between the wires
- Add shield wires tied to power or ground, especially around clocks
- Upsize the victim driver or add a buffer
- Reduce long parallel routing by changing layers

## Example scenario

**This is an illustrative example, not a real person's story.**

Timing passes without coupling analysis and fails once it is enabled. A fresher finds the failing net running beside a fast clock for a long distance. Extra spacing or a shield is a reasonable fix to try.

## Interview answer

"Crosstalk is coupling between an aggressor and a victim. It changes delay when both switch and causes glitches when the victim is quiet. I fix it with spacing, shielding, buffering and layer changes."

## Related reading

- [IR Drop and Electromigration - The Power Problems That Show Up After Timing Closes](https://chipzovlsi.blogspot.com/2026/12/ir-drop-and-electromigration-power.html)
- [DRC, LVS and ERC - The Physical Verification Checks Between You and Tapeout](https://chipzovlsi.blogspot.com/2026/12/drc-lvs-and-erc-physical-verification.html)
