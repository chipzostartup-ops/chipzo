---
title: The Physical Design Flow - From Netlist to GDS in Nine Steps
slug: physical-design-flow
keyword: physical design flow
hook: Physical design is where the netlist becomes a real shape on silicon, and every step feeds the next.
cta: Save this map before your physical design interview.
tags: physical-design, pnr, asic, flow, interview
date: 2026-12-23
---

## Key takeaways

- Physical design converts a synthesised netlist into a manufacturable layout
- The order is floorplan, power plan, placement, CTS, routing, then signoff
- Each stage has its own timing goal and its own typical failures
- Timing is checked and repaired after every major step, not only at the end
- Signoff includes timing, power, physical verification and reliability checks
- The final output is a GDSII or OASIS file that the foundry uses

## The inputs

The flow starts with a gate-level netlist from synthesis, timing constraints, the standard cell and macro
libraries, technology files and any power intent. Everything after this works inside those inputs.

## The steps

1. **Floorplan.** Choose die size, macro placement, IO pins and the core area.
2. **Power plan.** Draw rings, stripes and rails so every cell receives power with acceptable drop.
3. **Placement.** Position the standard cells in rows, optimising wirelength, congestion and timing.
4. **Clock tree synthesis.** Build a balanced clock distribution network with low skew.
5. **Post-CTS optimisation.** Fix setup and hold now that real clocks exist.
6. **Routing.** Connect all the nets using the metal layers, obeying spacing and via rules.
7. **Post-route optimisation.** Repair timing, crosstalk and design rule issues caused by real wires.
8. **Filler and fill.** Insert filler cells and metal fill to meet continuity and density rules.
9. **Signoff.** Run final timing, power, IR drop, DRC, LVS and antenna checks, and generate the GDS.

## What changes at each stage

Early on, timing is estimated because wires do not exist yet. After placement wire lengths are
approximated. After routing they are extracted from real geometry and the numbers become trustworthy.

This is why timing keeps moving and why repair is repeated. A path that looked fine at placement can fail
after routing because the real resistance and coupling are worse than the estimate.

## Where most time goes

Floorplanning decisions have the largest long-term effect. Timing closure after routing takes the longest
calendar time. Signoff has the strictest rules, because errors here become silicon problems.

## How to answer in an interview

Say this:

"Physical design takes a netlist through floorplan, power plan, placement, CTS and routing, with timing
optimisation after each major step, then signoff checks for timing, power, IR drop, DRC, LVS and antenna.
The output is a GDS for the foundry. Estimates get replaced by real extracted values as the flow
advances, which is why I re-check timing after every stage."

## What to do next

Write one sentence for each step describing the single biggest risk in it. That sheet is the best
revision tool for this topic.
