---
title: Global vs Detailed Routing - How Millions of Nets Get Connected
slug: global-vs-detailed-routing
keyword: global routing vs detailed routing
hook: First decide the neighbourhoods a wire will pass through, then draw the exact street.
cta: Save this for your next interview.
tags: physical-design, pnr, drc, antenna, interview
date: 2027-01-12
---

## Key takeaways

- Global routing plans approximate paths across routing regions
- Detailed routing assigns exact tracks and vias
- Clock and power are routed before signal nets
- Violations are repaired in search-and-repair passes

## Global routing

The chip is divided into small regions called global cells. Each net gets a sequence of regions, with the goal of keeping demand below capacity and wire length low.

## Detailed routing

Wires are placed on real tracks following design rules for width and spacing. This stage creates the geometry that goes to manufacturing.

## After routing

Check DRC and LVS, fix antenna violations with layer jumps or diodes, then extract parasitics and rerun timing, because real wires differ from estimates.

## Example scenario

**This is an illustrative example, not a real person's story.**

Global routing looks acceptable, but detailed routing leaves many DRC errors in one corner. A fresher finds cells with crowded pins there and tries cell padding in placement.

## Interview answer

"Global routing plans and balances resources, detailed routing builds legal geometry, and extraction then gives accurate timing."

## Related reading

- [The ASIC Design Flow — And Which Stage Owns Timing Closure](https://chipzovlsi.blogspot.com/2026/11/the-asic-design-flow-and-which-stage.html)
- [The Physical Design Flow - From Netlist to GDS in Nine Steps](https://chipzovlsi.blogspot.com/2026/12/the-physical-design-flow-from-netlist.html)
