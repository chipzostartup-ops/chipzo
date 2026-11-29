---
title: DFT, Scan Chains and ATPG - What a Fresher Should Actually Know
slug: dft-scan-atpg
keyword: dft scan atpg
hook: DFT is not testing. It is designing the chip so testing is possible.
cta: Save this. DFT questions separate candidates who only know RTL from candidates who know the flow.
tags: dft, scan, atpg, asic, interview
date: 2026-12-10
---

## Key takeaways

- DFT adds testability to the design; it does not test the chip by itself
- Controllability and observability are the two properties that make a node testable
- A scan chain turns flip-flops into a shift register in test mode
- Scan insertion happens after synthesis and before placement
- Stuck-at and transition faults are the two basic fault models
- ATPG generates patterns; coverage tells you what those patterns actually prove

## The problem DFT solves

A manufactured chip can have a wire shorted to ground, a via that did not connect, or a transistor stuck on. To find those defects, you need to drive a node to a known value and observe the result somewhere.

In a normal sequential design, most internal nodes are buried behind flip-flops and combinational logic. You cannot set them directly, and you cannot see them directly. That is the testability problem.

DFT changes the design so those nodes become controllable and observable.

## Controllability and observability

**Controllability** is the ability to set a node to 0 or 1 from the primary inputs. **Observability** is the ability to see that node's value at a primary output.

A node buried ten levels deep with no scan access is hard to control and hard to observe. A scan chain gives you both: you can shift a value into any flop, and you can shift its captured value out.

## What a scan chain is

In test mode, each flip-flop is reconnected into a long shift register. The functional path is bypassed.

The chain has three phases:

1. **Shift**: load the test pattern into the flops, one bit per clock
2. **Capture**: pulse the functional clock once so the combinational logic evaluates
3. **Shift out**: read the captured values while loading the next pattern

Scan insertion happens after synthesis because it needs the actual gate-level netlist and the real flop list. It happens before placement because the scan connections affect routing.

## Stuck-at and transition faults

A **stuck-at** fault models a node permanently stuck at 0 or 1. It is the simplest fault model and the first one ATPG targets.

A **transition** fault models a node that is too slow to rise or fall. It catches delay defects that a stuck-at pattern would miss. Transition tests use two clock pulses: launch the transition, then capture the result.

No fault model is perfect. The goal is high coverage of realistic defects, not a mathematical proof for every possible failure.

## ATPG and coverage

ATPG (automatic test pattern generation) takes the netlist, the fault list and the scan structure, and produces patterns that detect the faults.

Coverage is the percentage of modelled faults that the patterns detect. High stuck-at coverage is the baseline. If coverage stalls, the usual causes are:

- Uncontrollable nodes, such as a tied-off input
- Unobservable nodes, such as logic feeding a spare output
- Redundant logic that no pattern can distinguish
- Black boxes or analog blocks with no model

The fix is usually a design change, not more patterns. That is why DFT starts early, not at the end.

## How to answer in an interview

Say this:

"DFT makes internal nodes controllable and observable. Scan chains turn flops into a shift register in test mode: shift in, capture with one functional clock, shift out. Insertion is after synthesis and before placement. ATPG targets fault models like stuck-at and transition, and coverage tells you which modelled faults the patterns detect. If coverage stalls, I look for uncontrollable or unobservable logic, not just more patterns."

Then mention that scan adds area and can affect timing, so it is a trade-off.

## What to do next

Look at a synthesized netlist and count the flip-flops. Imagine wiring them into one chain and ask how many cycles it takes to load a pattern. That number is why test time is a real cost, and why chain count is a design decision.
