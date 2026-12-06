---
title: IR Drop and Electromigration - The Power Problems That Show Up After Timing Closes
slug: ir-drop-electromigration
keyword: ir drop in vlsi
hook: A design can close timing at 0.9 V and still fail because the cells never actually see 0.9 V.
cta: Save this before your power integrity review.
tags: physical-design, ir-drop, electromigration, power, interview
date: 2026-12-19
---

## Key takeaways

- IR drop is the voltage lost across the resistance of the power grid when current flows
- Lower supply at a cell means a slower cell, so IR drop turns into timing failures
- Static IR drop uses average current, and dynamic IR drop uses switching bursts
- Electromigration is metal wearing out because high current density moves atoms
- IR drop is a performance problem today, and electromigration is a reliability problem over years
- Both are fixed in the metal, by widening wires, adding stripes or vias, and cutting the current

## IR drop

Power reaches cells through a mesh of metal that has resistance. When current flows, Ohm's law says the
voltage across that resistance is V equals I times R, and the cell at the far end of the mesh sees less
than the supply.

A smaller supply slows the cell, so a path that passed timing at nominal voltage can fail at the
drooped voltage.

## Static and dynamic

**Static IR drop** uses average current and shows whether the grid is weak across the chip. It is the
first check and finds the obvious thin spots.

**Dynamic IR drop** uses actual switching current over time. A burst of cells switching at the same clock
edge pulls a spike of current that the grid and package cannot supply instantly. The result is a short
voltage dip right when it hurts most. Decoupling capacitors nearby help by supplying that spike locally.

## Electromigration

**Electromigration** is the slow movement of metal atoms in a wire pushed by a flow of electrons.
Where current density is high, atoms are pushed away, which leaves a gap that becomes an open circuit,
and pile up elsewhere, which can short to a neighbour.

It does not fail on day one. It fails after months or years, and it speeds up with temperature. That is
why it is a reliability check rather than a performance one.

Narrow wires, single vias and high-activity nets are the usual victims. Clock nets are worse than data
nets because they toggle every cycle.

## How they get fixed

For IR drop:

- add power stripes and rails, and use more vias between layers
- place decoupling capacitors near high-activity blocks
- spread switching so large groups do not toggle together

For electromigration:

- widen the wire or use multiple vias
- reduce the load on the driver so less current flows
- move the net to a thicker upper metal layer

## How to answer in an interview

Say this:

"IR drop is the voltage lost across grid resistance, and it slows cells so it shows up as timing
failures. I check static drop for weak spots and dynamic drop for switching bursts. Electromigration is
metal damage from high current density, which is a lifetime issue. Both are fixed by strengthening the
metal and lowering current."

## What to do next

Look at a chip photo or a power grid picture and find where the stripes are widest. That region usually
feeds the highest-current block, and the reasoning is the same one you just used.
