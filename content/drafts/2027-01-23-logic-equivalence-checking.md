---
title: Logic Equivalence Checking - Proving the Netlist Still Matches the RTL
slug: logic-equivalence-checking
keyword: logic equivalence checking
hook: Tools rewrite your logic many times. Something has to prove they did not change it.
cta: Save this for your next interview.
tags: verification, asic, rtl, interview
date: 2027-01-23
---

## Key takeaways

- LEC is a formal comparison between two versions of a design
- It needs no test vectors
- It runs after synthesis and again after physical design changes
- It checks function, not timing

## How it works

The tool matches key points, mainly registers and ports, in the reference and revised designs. It then proves that the combinational logic feeding each matched point is equivalent.

## Why it can fail

- Registers were merged, removed or retimed and the tool was not told
- Test logic was inserted and scan mode was not tied off
- Clock gating cells were added
- A manual edit really did change the function

## Debugging

Check unmatched points first, because mapping problems cause most false failures. Then study the counterexample pattern for the real mismatches.

## Example scenario

**This is an illustrative example, not a real person's story.**

LEC fails on hundreds of points after test insertion. Instead of reading each one, a fresher checks the setup and finds scan enable was not held inactive. After constraining it, the false failures disappear.

## Interview answer

"LEC formally proves that the netlist implements the same function as the RTL. It complements STA, which checks timing but not function."

## Related reading

- [UVM Sequence, Sequence Item, Sequencer and Driver - Who Talks to Whom](https://chipzovlsi.blogspot.com/2026/12/uvm-sequence-sequence-item-sequencer.html)
- [Constrained Random Verification - Why Random Tests Find Bugs Directed Tests Never Will](https://chipzovlsi.blogspot.com/2026/12/constrained-random-verification-why.html)
