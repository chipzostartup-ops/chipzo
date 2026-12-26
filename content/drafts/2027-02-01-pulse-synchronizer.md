---
title: Pulse Synchronizer - Sending a One-Cycle Pulse Across Clocks
slug: pulse-synchronizer
keyword: pulse synchronizer
hook: A short pulse from a fast clock can vanish before the slow clock sees it.
cta: Save this for your next interview.
tags: cdc, rtl, interview
date: 2027-02-01
---

## Key takeaways

- A two flop synchronizer alone can miss a short pulse
- Turn the pulse into a level change, then synchronize the level
- Detect the change in the destination domain
- Pulses must not arrive too close together

## The method

In the source domain, flip a toggle bit on every pulse. In the destination domain, pass the toggle through two flip-flops and compare it with a third. A difference means one pulse.

```
always_ff @(posedge src_clk or negedge src_rst_n)
  if (!src_rst_n)     toggle <= 1'b0;
  else if (src_pulse) toggle <= ~toggle;

always_ff @(posedge dst_clk or negedge dst_rst_n)
  if (!dst_rst_n) {s3, s2, s1} <= 3'b000;
  else            {s3, s2, s1} <= {s2, s1, toggle};

assign dst_pulse = s2 ^ s3;
```

## The limit

If the toggle flips twice before the destination samples it, both events are lost. Keep source pulses at least two destination clock cycles apart. If you cannot promise that, use a handshake or an asynchronous FIFO.

## Reset

Reset both sides together. Resetting only the source while the toggle is high can create a false pulse.

## Example scenario

**This is an illustrative example, not a real person's story.**

An interrupt pulse from a 500 MHz block is sometimes missed by a 100 MHz controller. A toggle synchronizer fixes it, and an assertion checks the spacing between pulses.

## Interview answer

"I convert the pulse to a toggle, synchronize it with two flops and XOR with a delayed copy. The source must respect a minimum pulse spacing."

## Related reading

- [Metastability and Synchronizers](https://chipzovlsi.blogspot.com/2026/12/metastability-why-one-flip-flop-is.html)
- [Clock Domain Crossing Techniques](https://chipzovlsi.blogspot.com/2026/11/clock-domain-crossing-4-techniques.html)
