---
title: Stuck-At vs Transition Faults - What Scan Tests Actually Look For
slug: stuck-at-vs-transition-faults
keyword: fault models dft
hook: A chip can pass every stuck-at test and still be too slow to ship, which is why a second fault model exists.
cta: Save this if you are preparing for a DFT interview.
tags: dft, atpg, fault-models, testing, interview
date: 2026-12-24
---

## Key takeaways

- A fault model is a simplified description of how a manufacturing defect behaves
- Stuck-at faults assume a node is permanently tied to 0 or 1
- Transition faults assume a node is too slow to change in time
- Stuck-at tests are static, and transition tests need two clock pulses at speed
- Fault coverage is the share of modelled faults that the test patterns detect
- Real defects are many, so models are a practical way to generate patterns

## Why models exist

A real defect, such as a tiny short or a thin wire, can behave in many ways. Generating a test for each
possible defect is impossible, so DFT uses a **fault model**, a simple abstraction that patterns can be
generated against and that catches many real defects as a side effect.

## Stuck-at faults

The **stuck-at** model says a pin is stuck at logic 0 or logic 1, regardless of what drives it. To detect
one, a test must do two things: set the node to the opposite value, and propagate the effect to an
observable point, typically a scan flop.

It is easy to model and gives good coverage of gross defects such as shorts to power or ground and opens
that leave a node floating. Because it is a static check, it can run at a slow clock rate.

## Transition faults

Some defects do not fix a value; they only delay it. A resistive via or a weak transistor may still reach
the correct value, but too late for the clock period.

The **transition fault** model captures this. It assumes a node is slow to rise or slow to fall. To
detect one, the test must launch a transition and capture the result one functional period later.

That needs two clock pulses at the real operating speed: one to launch and one to capture. Two common
schemes are launch-on-shift and launch-on-capture, which differ in how the launch transition is created.

## What this means for coverage

Fault coverage is detected faults divided by total modelled faults, and a typical target is above 98
percent for stuck-at. Transition coverage is usually lower, because some faults cannot be launched or
captured through the scan structure.

Both are needed. Stuck-at finds hard failures and transition finds timing-related ones that appear at
speed. Other models, such as bridging and path delay, are used on top for extra quality.

## How to answer in an interview

Say this:

"A fault model abstracts a defect so ATPG can generate patterns. Stuck-at assumes a node is tied to 0 or
1 and is tested statically. Transition faults assume a node is too slow, so I launch a transition and
capture it at speed with two clock pulses. I use both, because stuck-at catches hard defects and
transition catches delay defects."

## What to do next

Take a two-input AND gate and list all its stuck-at faults. Then find an input pattern that detects each
one, which is the core idea behind ATPG.
