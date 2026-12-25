---
title: ECO in VLSI - Fixing a Design Late Without Starting Again
slug: engineering-change-order
keyword: eco in vlsi
hook: A bug found near tapeout rarely means rerunning the whole flow.
cta: Save this for your next interview.
tags: physical-design, timing, asic, interview
date: 2027-01-01
---

## Key takeaways

- ECO means a small, controlled change to an existing netlist or layout
- Timing ECOs resize, swap or buffer cells
- Functional ECOs change logic
- Metal-only ECOs use spare cells to avoid new base masks

## Timing ECO

To fix setup, upsize drivers or swap to lower threshold cells. To fix hold, add delay buffers. Every change must be rechecked in all corners, because a fix in one can break another.

## Functional ECO

The RTL is changed, the netlist is patched with minimum edits, and equivalence checking proves the patch matches the new RTL.

## Spare cells

Unused gates are scattered through the layout. After base layers are made, only metal layers are changed to wire them in, which saves cost and time.

## Interview answer

"An ECO is a targeted late change. I keep it minimal, then rerun LEC, STA and physical checks."
