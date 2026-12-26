---
title: Reset Synchronizer - Assert Asynchronously, Release Synchronously
slug: reset-synchronizer
keyword: reset synchronizer
hook: A small two flip-flop circuit prevents a whole class of start-up failures.
cta: Save this for your next interview.
tags: rtl, verilog, cdc, synchronizer, interview
date: 2027-01-09
---

## Key takeaways

- Asynchronous assertion resets the chip even without a clock
- Synchronous release lets all flops leave reset on a known edge
- Each clock domain needs its own reset synchronizer

## The circuit

```
always_ff @(posedge clk or negedge arst_n) begin
  if (!arst_n) begin
    ff1     <= 1'b0;
    rst_n_s <= 1'b0;
  end else begin
    ff1     <= 1'b1;
    rst_n_s <= ff1;
  end
end
```

## How it behaves

When `arst_n` falls, both flops clear immediately. When it rises, a 1 shifts through two flops, so `rst_n_s` is released just after a clock edge. The second flop gives any metastability in the first time to settle.

## Common mistakes

Using one synchronized reset across unrelated clocks, or using the raw reset on some flops and the synchronized one on others.

## Example scenario

**This is an illustrative example, not a real person's story.**

A design has two clocks and one synchronized reset shared by both. A fresher is asked why the second domain behaves randomly after reset. Its release is not synchronous to that clock, so it needs its own synchronizer.

## Interview answer

"I assert asynchronously so reset works without a clock, and deassert synchronously so recovery and removal are met. I use one synchronizer per clock domain."

## Related reading

- [Clock Domain Crossing — The 4 Techniques Interviewers Actually Test](https://chipzovlsi.blogspot.com/2026/11/clock-domain-crossing-4-techniques.html)
- [Metastability - Why One Flip-Flop Is Never Enough](https://chipzovlsi.blogspot.com/2026/12/metastability-why-one-flip-flop-is.html)
