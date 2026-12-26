---
title: Memory BIST - How a Chip Tests Its Own RAM
slug: memory-bist
keyword: memory bist
hook: Testing large memories from outside is slow, so the chip carries its own tester.
cta: Save this for your next interview.
tags: dft, testing, interview
date: 2027-01-07
---

## Key takeaways

- MBIST is on-chip logic that tests embedded memories
- It has a controller, address and data generators and a comparator
- March algorithms walk through addresses writing and reading patterns
- Repair can swap bad rows or columns for spares

## Why not scan

Scan ATPG targets logic gates. Memories are dense arrays with their own failure types, such as coupling between neighbouring cells, and need ordered read and write sequences.

## March tests

A March test performs a fixed set of operations on every address in increasing and decreasing order. March C- is a well known example that detects stuck-at, transition and many coupling faults.

## In the flow

MBIST is inserted around memories, runs at functional speed, and reports pass or fail, sometimes with failing addresses for repair.

## Example scenario

**This is an illustrative example, not a real person's story.**

A chip passes scan tests but fails when software uses one memory. A fresher learns that scan did not test the RAM array. The March test in memory BIST is meant for that.

## Interview answer

"MBIST generates March sequences on chip, compares results at speed, and can drive redundancy repair."

## Related reading

- [DFT, Scan Chains and ATPG - What a Fresher Should Actually Know](https://chipzovlsi.blogspot.com/2026/12/dft-scan-chains-and-atpg-what-fresher.html)
- [Stuck-At vs Transition Faults - What Scan Tests Actually Look For](https://chipzovlsi.blogspot.com/2026/12/stuck-at-vs-transition-faults-what-scan.html)
