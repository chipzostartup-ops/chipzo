---
title: The Antenna Effect - How a Wire Can Destroy a Transistor During Manufacturing
slug: antenna-effect
keyword: antenna violation
hook: A gate oxide can be damaged before the chip ever powers on, and the cause is a piece of metal acting as an antenna.
cta: Save this for your physical design interview.
tags: physical-design, antenna, signoff, manufacturing, interview
date: 2026-12-21
---

## Key takeaways

- During plasma etching, metal collects charge while it is still connected only to a gate
- That charge can break down the thin gate oxide of the transistor it feeds
- The risk grows with the ratio of metal area to gate area
- Fixes include jumping the wire to a higher layer, adding a diode, or inserting a buffer
- The check is per layer, because charge accumulates as each layer is built
- It is a yield and reliability issue, not a timing issue

## What actually happens

Chips are built layer by layer. After a metal layer is deposited, plasma is used to etch it into wires.
The plasma deposits charge onto every exposed conductor.

If a long wire is connected to a transistor gate but not yet to a source or drain, that charge has no
path to the substrate. It builds up on the wire and raises the voltage across the gate oxide. Oxide is
only a few atoms thick at modern nodes, so a high enough voltage damages it, which reduces reliability
or kills the transistor.

## The antenna ratio

The foundry defines a rule: the ratio of the connected metal area to the gate area must stay below a
limit. A large piece of metal on a small gate is the dangerous case.

Because charge accumulates layer by layer, the check is done separately at each metal level, and the
accumulation counts only the metal that exists at that stage of the build.

## How to fix it

- **Layer jumping**: route the long wire up to a higher metal near the gate. The long segment is not
  built until after the diode junction exists, so it cannot charge the gate during the earlier steps.
- **Antenna diode**: add a reverse-biased diode near the gate that gives the charge a path to the
  substrate.
- **Buffer insertion**: break the long wire so each piece has a smaller area connected to the gate.

Tools typically insert diodes and fix jumps automatically during routing, which is why violations
appear mostly in hand-routed or late ECO changes.

## Why it is easy to miss

Antenna violations do not affect function or timing in simulation. They only show up in the antenna
rule check at signoff, and a skipped check can mean degraded yield across the production run.

## How to answer in an interview

Say this:

"The antenna effect is charge collected by metal during plasma etching that damages a connected gate
oxide. It scales with metal area over gate area and is checked per layer. I fix it with layer jumping,
an antenna diode, or buffering, and I catch it in the signoff antenna check."

## What to do next

Look up your PDK's antenna rule and note the maximum ratio. Then estimate how long a minimum-width wire
can be before one small gate violates it.
