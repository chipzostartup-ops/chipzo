---
title: The Four Timing Paths - Input, Register and Output Paths Explained
slug: timing-paths-four-types
keyword: timing paths in sta
hook: Before you can read a timing report, you need to know where a path starts and where it ends.
cta: Save this for your next interview.
tags: sta, timing, sdc, interview
date: 2027-01-08
---

## Key takeaways

- A timing path starts at a clock pin of a register or an input port
- It ends at a data pin of a register or an output port
- That gives four path types
- Each type needs the right constraint to be checked properly

## The four types

1. Input to register
2. Register to register
3. Register to output
4. Input to output

## How they are constrained

Register to register paths are covered by `create_clock`. Input paths need `set_input_delay`, which tells the tool how much of the period was used outside the block. Output paths need `set_output_delay`, which reserves time for logic outside the block.

Pure input to output paths have no register inside the block. They are constrained with input and output delays against a virtual clock, or with `set_max_delay`.

## A common mistake

Leaving ports unconstrained. The report then looks clean because nothing was checked. Run `check_timing` early and fix unconstrained endpoints before you trust any slack number.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher is happy that the timing report is clean. A colleague runs check_timing and finds that several input ports have no input delay. Those paths were never checked, so the clean report meant very little.

## Interview answer

"Start points are input ports and register clock pins, end points are output ports and register data pins. Combining them gives the four path types."

## Related reading

- [SDC Constraints - The Five Commands That Tell the Tools What Your Chip Must Do](https://chipzovlsi.blogspot.com/2026/12/sdc-constraints-five-commands-that-tell.html)
- [Multicycle Path vs False Path - The Exceptions That Can Hide a Real Bug](https://chipzovlsi.blogspot.com/2026/12/multicycle-path-vs-false-path.html)
