---
title: UVM Scoreboard - Deciding Whether the Design Is Actually Right
slug: uvm-scoreboard-basics
keyword: uvm scoreboard
hook: Stimulus finds nothing unless something is checking the answers.
cta: Save this for your next interview.
tags: uvm, verification, testbench, interview
date: 2027-01-11
---

## Key takeaways

- Monitors send observed transactions through analysis ports
- The scoreboard predicts expected results with a reference model
- It compares expected and actual, then reports mismatches
- It must also check that nothing is left over at the end

## Structure

The input monitor feeds the predictor. The output monitor feeds the comparator. `uvm_tlm_analysis_fifo` is a convenient buffer between monitors and the scoreboard.

## In-order and out-of-order

If the design returns results in order, a queue is enough. If responses can be reordered, store expected items in an associative array keyed by an ID.

## The silent pass trap

A scoreboard that never receives anything reports zero errors. In `check_phase`, fail the test if the expected queue is not empty, or if no comparisons were made.

## Example scenario

**This is an illustrative example, not a real person's story.**

A regression reports zero errors for a week. A fresher then adds a comparison counter and finds it is zero because the monitor was never connected. Now the test fails when nothing is compared.

## Interview answer

"I predict from the input monitor, compare with the output monitor, match by order or ID, and check for leftovers and zero comparisons."

## Related reading

- [Constrained Random Verification - Why Random Tests Find Bugs Directed Tests Never Will](https://chipzovlsi.blogspot.com/2026/12/constrained-random-verification-why.html)
- [Functional Coverage vs Code Coverage](https://chipzovlsi.blogspot.com/2026/12/functional-coverage-vs-code-coverage.html)
