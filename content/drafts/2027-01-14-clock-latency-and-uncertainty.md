---
title: Clock Latency and Uncertainty - What set_clock_uncertainty Is Really Covering
slug: clock-latency-and-uncertainty
keyword: clock latency and uncertainty
hook: The clock in your constraints is perfect. The clock on silicon is not.
cta: Save this for your next interview.
tags: sta, sdc, skew, jitter, cts
date: 2027-01-14
---

## Key takeaways

- Source latency is the delay from the clock origin to the clock definition point
- Network latency is the delay from that point to the register clock pins
- Uncertainty is margin for jitter, skew and extra guard band
- Values change before and after clock tree synthesis

## Before CTS

The clock tree does not exist yet, so the clock is ideal. You estimate latency with `set_clock_latency` and cover expected skew plus jitter with `set_clock_uncertainty`.

## After CTS

The tree is real. You use `set_propagated_clock` so the tool calculates actual latency and skew. Uncertainty is then reduced, because skew is no longer an estimate. Jitter and margin remain.

## Setup and hold are different

Setup uncertainty usually includes jitter, because launch and capture happen on different edges. Hold is checked on the same edge, so cycle-to-cycle jitter largely does not apply and hold uncertainty is smaller.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher keeps the pre-CTS uncertainty value after clock tree synthesis. Skew is now counted twice, once in the propagated clock and again in the margin, so the team chases violations that are partly artificial.

## Interview answer

"Pre-CTS uncertainty models skew plus jitter plus margin. Post-CTS, skew comes from the propagated clock, so uncertainty keeps only jitter and margin."

## Related reading

- [Multicycle Path vs False Path - The Exceptions That Can Hide a Real Bug](https://chipzovlsi.blogspot.com/2026/12/multicycle-path-vs-false-path.html)
- [WNS, TNS and What a Timing Report Hides](https://chipzovlsi.blogspot.com/2026/12/wns-tns-and-what-timing-report-hides.html)
