---
title: What a Classic Verilog Paper Teaches About Blocking and Non-Blocking
slug: lessons-from-cummings-nonblocking-paper
keyword: cummings nonblocking assignments guidelines
hook: A conference paper from 2000 still answers one of the most asked Verilog interview questions.
cta: Save this for your next interview.
tags: rtl, verilog, verification, interview
date: 2027-01-16
---

Clifford E. Cummings of Sunburst Design presented a well known paper on nonblocking assignments at SNUG San Jose in 2000. We read it and explain the main ideas in our own words.

## Key takeaways

- A blocking assignment updates its left side at once
- A nonblocking assignment reads first and updates later in the same time step
- The wrong choice can make simulation disagree with hardware
- A few simple habits prevent most races

## The problem in one picture

Picture two clocked blocks, each copying the other's value. With blocking assignments, the simulator may run either block first, so the result depends on that order. That is a race. With nonblocking assignments, both right sides are read before either left side changes, so the two values swap cleanly.

```
always_ff @(posedge clk) y1 <= y2;
always_ff @(posedge clk) y2 <= y1;
```

## The habits

Summarised from the paper's guidelines:

1. Sequential logic: use nonblocking
2. Latches: use nonblocking
3. Combinational logic in an always block: use blocking
4. Sequential and combinational logic in one block: use nonblocking
5. Do not mix the two kinds in one block
6. Do not assign one variable from more than one block

The paper also advises using `$strobe` to print values updated by nonblocking assignments, and avoiding `#0` delays.

## Why correct synthesis is not enough

Synthesis may still build the gates you wanted from badly written code. The danger is that your simulation shows something else, so your testing no longer describes the chip.

## What has changed since

The paper was written for Verilog. In SystemVerilog, `always_ff`, `always_comb` and `always_latch` let you state your intent, and tools can warn when the code does not match it. The scheduling ideas still apply.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher writes a two stage shift register with blocking assignments. In simulation the input reaches the output in one clock. Changing to nonblocking gives the intended two clocks.

## Try this today

Write the two stage shift register both ways, simulate both, and explain the waveforms aloud.

## Interview answer

"I use nonblocking for sequential logic and blocking for combinational logic, never mix them in one block, and drive each variable from one block, so simulation matches the hardware."

Source: [Clifford E. Cummings, Nonblocking Assignments in Verilog Synthesis, SNUG 2000](https://rfsoc.mit.edu/6S965/_static/F24/lectures/CummingsSNUG2000SJ_NBA.pdf) (copy hosted on an MIT course page). Chipzo is not affiliated with the author.

## Related reading

- [Blocking vs Non-Blocking in Verilog - The Race You Create Yourself](https://chipzovlsi.blogspot.com/2026/12/blocking-vs-non-blocking-in-verilog.html)
- [Seven Verilog Coding Mistakes That Compile Fine and Fail in Hardware](https://chipzovlsi.blogspot.com/2026/12/seven-verilog-coding-mistakes-that.html)
