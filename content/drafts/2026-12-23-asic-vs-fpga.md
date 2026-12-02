---
title: ASIC vs FPGA - How to Choose and How to Answer When Interviewers Ask
slug: asic-vs-fpga
keyword: asic vs fpga
hook: Neither is better. The choice comes down to volume, speed, power and how much a mistake costs.
cta: Save this for your next fundamentals interview.
tags: asic, fpga, career, architecture, interview
date: 2026-12-23
---

## Key takeaways

- An ASIC is custom silicon fixed at manufacture, and an FPGA is reconfigurable after manufacture
- ASICs have high up-front cost and low unit cost, and FPGAs are the opposite
- ASICs reach higher clock speeds and lower power for the same function
- FPGAs let you fix bugs by reprogramming, while an ASIC bug can mean a new mask set
- FPGAs are widely used for prototyping ASICs before tapeout
- The two flows share RTL but differ in the back end

## What each one is

An **ASIC** is an application-specific integrated circuit. The design is turned into masks and
fabricated, and the function is fixed forever.

An **FPGA** is a chip full of programmable logic blocks, memories and routing. A configuration file sets
what they do, and it can be replaced at any time.

## Cost and volume

An ASIC needs masks, which cost a very large sum at advanced nodes, plus a long design and verification
effort. Once that is paid, each additional chip is cheap. It makes sense when you will ship many units.

An FPGA has no mask cost and a short path to a working product, but each unit is expensive. It makes
sense for low volume, fast time to market or products that must adapt in the field.

## Performance and power

A custom circuit uses exactly the transistors it needs, so an ASIC runs faster and uses less power for
the same function. An FPGA carries the overhead of programmability: configuration memory, general
routing and lookup tables that are partly unused.

## Risk and flexibility

If an FPGA design has a bug, you rebuild and reprogram. If an ASIC has a bug after tapeout, you may
need a metal-only fix or a completely new mask set, which costs months and money. This is why ASIC
verification is so much heavier.

## How the flows differ

Both start with RTL, simulation and synthesis. For an FPGA the tools then map to lookup tables, place
and route onto fixed resources, and generate a bitstream.

An ASIC adds floorplanning, clock tree synthesis, power planning, physical verification and DFT. These
steps are where most ASIC specialisation sits.

## How to answer in an interview

Say this:

"An ASIC is fixed custom silicon with high non-recurring cost and low unit cost, better speed and power.
An FPGA is reconfigurable, with low upfront cost but higher unit cost and worse efficiency. I pick an
ASIC for high volume and tight power or speed, and an FPGA for prototyping, low volume or when the
design must change after deployment."

## What to do next

Pick a product you use, such as a router or a camera, and decide which one fits and why. Defending a
choice is the real interview skill.
