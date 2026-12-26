---
title: Recovery and Removal Checks - Timing Rules for Asynchronous Reset
slug: recovery-and-removal-checks
keyword: recovery and removal time
hook: An asynchronous reset is not free from timing. Releasing it at the wrong moment can corrupt state.
cta: Save this for your next interview.
tags: sta, timing, rtl, interview
date: 2027-01-20
---

## Key takeaways

- Recovery and removal apply to asynchronous control pins such as reset and set
- They matter at deassertion, when the control is released
- Recovery is similar to setup
- Removal is similar to hold

## Definitions

**Recovery time** is the minimum time the reset must be released before the active clock edge. **Removal time** is the minimum time the reset must stay active after the active clock edge.

If release falls inside this window, the flip-flop can become metastable, or different flops can leave reset on different cycles.

## Why release matters more than assertion

Assertion forces the output to a known value regardless of the clock. Release hands control back to the clock, so it has to be synchronous to that clock.

## The standard fix

Use a reset synchronizer: assert asynchronously, deassert synchronously through two flip-flops. STA can then check recovery and removal on the synchronized reset.

## Example scenario

**This is an illustrative example, not a real person's story.**

A board powers up correctly most of the time but now and then starts in a strange state. The fresher finds that reset is released asynchronously to the clock. A reset synchronizer is the first thing to add.

## Interview answer

"Recovery and removal are the setup and hold equivalents for asynchronous controls. They protect the deassertion edge, which is why we synchronize reset release."

## Related reading

- [WNS, TNS and What a Timing Report Hides](https://chipzovlsi.blogspot.com/2026/12/wns-tns-and-what-timing-report-hides.html)
- [OCV, AOCV and POCV - Why Timing Analysis Adds Pessimism on Purpose](https://chipzovlsi.blogspot.com/2026/12/ocv-aocv-and-pocv-why-timing-analysis.html)
