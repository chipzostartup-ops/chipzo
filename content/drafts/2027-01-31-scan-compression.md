---
title: Scan Compression - Testing Faster Through Fewer Pins
slug: scan-compression
keyword: scan compression
hook: Long scan chains make tester time expensive.
cta: Save this for your next interview.
tags: dft, vlsi-basics, interview
date: 2027-01-31
---

## Key takeaways

- Shift time grows with the length of the longest scan chain
- Compression splits the flops into many short internal chains
- A decompressor feeds them and a compactor combines their outputs
- Unknown values must be handled

## The problem

A chip has a limited number of test pins. With one long chain per pin pair, each pattern needs a very large number of shift cycles, and tester memory fills up.

## The idea

A few input channels drive a decompressor, which fills many internal chains. A compactor, often built from XOR gates, reduces their outputs to a few output channels. Shorter chains mean fewer shift cycles.

This works because a test pattern usually needs only a small share of the bits to have specific values. The rest can be filled by the decompressor.

## The trade-offs

- Extra logic and routing
- An unknown value can hide other bits in an XOR compactor, so masking is used
- Diagnosis of a failing part is harder
- Very aggressive compression can lower coverage or raise pattern count

## A simple number

100000 flops in 10 chains means 10000 shifts per load. In 500 internal chains it means 200.

## Example scenario

**This is an illustrative example, not a real person's story.**

After adding compression, coverage drops slightly. The engineer traces unknown values to an uninitialised memory output, blocks them in test mode and reruns pattern generation.

## Interview answer

"Compression trades a little logic for much less test time, using many short chains between a decompressor and a compactor."

## Related reading

- [The ASIC Design Flow](https://chipzovlsi.blogspot.com/2026/11/the-asic-design-flow-and-which-stage.html)
- [RTL Design vs Verification](https://chipzovlsi.blogspot.com/2026/11/rtl-design-vs-verification-how-to-pick.html)
