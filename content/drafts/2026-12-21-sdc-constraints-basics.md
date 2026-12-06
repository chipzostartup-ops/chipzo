---
title: SDC Constraints - The Five Commands That Tell the Tools What Your Chip Must Do
slug: sdc-constraints-basics
keyword: sdc constraints
hook: Synthesis and timing tools do exactly what the constraints say, and nothing else.
cta: Save this and write your first SDC file from it.
tags: sdc, synthesis, sta, constraints, interview
date: 2026-12-21
---

## Key takeaways

- SDC is the file that tells synthesis, place and route and STA the timing goals
- create_clock defines the clock, and everything else is timed against it
- Input and output delays describe the outside world around the chip boundary
- Exceptions such as false paths and multicycle paths modify the default single-cycle rule
- A missing constraint means an unchecked path, not a passing path
- Constraints must be consistent across the whole flow

## Why constraints matter

Without constraints the tool does not know what speed you need. Synthesis will happily produce the
smallest design, and STA will report nothing useful.

Constraints turn timing from an output into a target. Everything in the flow works to meet them.

## The core commands

**create_clock** defines a clock on a port or pin with a period and waveform. Every sequential path is
timed relative to it.

**set_input_delay** says how long after the clock edge an input signal arrives from outside. It gives
the tool the external launch timing so internal logic receives the right budget.

**set_output_delay** says how much of the clock period the outside world needs after the signal leaves
the chip. It reduces the time available inside.

**set_clock_uncertainty** adds margin for jitter and skew that is not yet known, and shrinks the
available period.

**set_load and set_driving_cell** describe what the chip sees on its outputs and what drives its inputs.

## Exceptions

When the default one-cycle rule is wrong, exceptions fix it:

- set_false_path for paths that never matter
- set_multicycle_path for paths that get more than one cycle
- set_clock_groups for clocks that are asynchronous to each other

Each one removes or relaxes a check, so each needs a reason you can defend.

## What goes wrong

The classic failures are **unconstrained paths**, where a clock or port has no definition and silently
gets no check, and **over-constraining**, where an overly tight number forces the tools to burn area and
power for no benefit.

Generated clocks are another trap. A divided clock must be declared with create_generated_clock, or
every flop on it is unconstrained.

## How to answer in an interview

Say this:

"SDC tells the tools the timing goals. I define clocks with create_clock, describe the chip boundary
with input and output delays, add uncertainty, and describe loads and drivers. Then I add exceptions
only where I can justify them, and I check for unconstrained paths so nothing passes by being ignored."

## What to do next

Write an SDC for a design with one 500 MHz clock (a 2 ns period) and a 0.5 ns external delay on each side. Then run a
check for unconstrained endpoints and see which ones remain.
