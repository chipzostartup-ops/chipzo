---
title: Placement and Congestion - Why Cells Cannot Just Sit Anywhere
slug: placement-and-congestion
keyword: congestion in physical design
hook: If there is not enough room for wires, good timing on paper does not matter.
cta: Save this for your next interview.
tags: physical-design, pnr, floorplanning, interview
date: 2027-01-06
---

## Key takeaways

- Placement assigns a legal location to every standard cell
- Global placement spreads cells, legalisation removes overlaps
- Congestion means routing demand exceeds available tracks
- Fixing it early is far cheaper than at routing

## Causes

- Very high local utilisation
- Cells with many pins packed together
- Narrow channels between macros
- Large multiplexers and highly connected logic

## Fixes

Add placement blockages or partial blockages, apply cell padding to pin-dense cells, widen macro channels, or revisit the floorplan. Sometimes restructuring the RTL, for example a huge mux, is the real fix.

## Reading the map

Look at overflow per layer and direction. A small spot may be routable with detours. A large connected red region usually is not.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher sees heavy congestion between two macros and keeps rerunning the router. The channel is simply too narrow. Changing the floorplan solves what routing effort could not.

## Interview answer

"I check the congestion map after placement, find the cause, and fix it with floorplan changes, blockages, padding or RTL restructuring."

## Related reading

- [DRC, LVS and ERC - The Physical Verification Checks Between You and Tapeout](https://chipzovlsi.blogspot.com/2026/12/drc-lvs-and-erc-physical-verification.html)
- [The ASIC Design Flow — And Which Stage Owns Timing Closure](https://chipzovlsi.blogspot.com/2026/11/the-asic-design-flow-and-which-stage.html)
