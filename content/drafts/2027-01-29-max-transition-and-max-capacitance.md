---
title: Max Transition and Max Capacitance Violations
slug: max-transition-and-max-capacitance
keyword: max transition and max capacitance
hook: A net can meet timing and still break a library limit.
cta: Save this for your next interview.
tags: sta, physical-design, interview
date: 2027-01-29
---

## Key takeaways

- Transition, or slew, is how long a signal takes to change level
- Max capacitance limits the load an output pin may drive
- Both are design rule constraints and are fixed alongside timing

## Why limits exist

Cell delays come from library tables indexed by input slew and output load. Outside the characterised range the numbers are less trustworthy. A slow edge also keeps both transistor networks on for longer, which wastes short circuit power.

## Common causes

- A small cell driving many loads
- A long route with high resistance and capacitance
- High fanout nets that were not buffered

## Fixes

- Use a stronger driver
- Insert buffers to split a long wire or a large fanout
- Move loads closer, or use a wider or higher routing layer

A stronger driver has a larger input capacitance, so check the stage before it too.

## Read the report

Look for the pin, the limit, the actual value and the slack. Many violations often share one driver, so fix the driver once instead of each load.

## Example scenario

**This is an illustrative example, not a real person's story.**

An enable net drives 200 flip-flops from one small gate and shows hundreds of transition violations. Building a buffer tree on the net clears them together.

## Interview answer

"I find the driver, then reduce its load or strengthen it: upsize, buffer or shorten the net, and recheck timing afterwards."

## Related reading

- [Setup Time vs Hold Time](https://chipzovlsi.blogspot.com/2026/11/setup-time-vs-hold-time-difference-that.html)
- [The ASIC Design Flow](https://chipzovlsi.blogspot.com/2026/11/the-asic-design-flow-and-which-stage.html)
