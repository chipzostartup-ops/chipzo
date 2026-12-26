---
title: What Logic Synthesis Actually Does - RTL to Gates in Three Steps
slug: what-logic-synthesis-does
keyword: logic synthesis steps
hook: Synthesis is not just translation. It is translation under constraints.
cta: Save this for your next interview.
tags: rtl, sdc, timing, asic, interview
date: 2027-01-04
---

## Key takeaways

- Synthesis turns RTL into a netlist of library cells
- It needs RTL, a cell library and timing constraints
- The steps are translation, optimisation and mapping
- Results must be checked, not assumed

## The three steps

1. **Translation** reads the RTL and builds a technology independent representation
2. **Optimisation** simplifies logic, shares resources and removes unused parts
3. **Mapping** picks real cells from the library to meet timing and area

## Why constraints matter

Without a clock definition the tool has no timing goal and will favour area. Over-constraining wastes area and power, because the tool upsizes cells to chase an impossible target.

## What to check afterwards

Look at the log for inferred latches and removed registers, review the timing and area reports, and run equivalence checking between RTL and netlist.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher runs synthesis without a clock constraint and is pleased with the small area. After adding the real clock, the tool picks larger cells and the area grows. The first result was never meeting any target.

## Interview answer

"Synthesis takes RTL, libraries and SDC, then translates, optimises and maps to gates. I check warnings, timing, area and equivalence."

## Related reading

- [Seven Verilog Coding Mistakes That Compile Fine and Fail in Hardware](https://chipzovlsi.blogspot.com/2026/12/seven-verilog-coding-mistakes-that.html)
- [Latch vs Flip-Flop — Why "A Latch Is Just a Bad Flip-Flop" Fails Interviews](https://chipzovlsi.blogspot.com/2026/11/latch-vs-flip-flop-why-latch-is-just.html)
