---
title: What a Student's FPGA Project Teaches About Testbenches
slug: lessons-from-a-student-fpga-project
keyword: testbench lessons for students
hook: The design worked in simulation. The board had other ideas.
cta: Save this for your next interview.
tags: rtl, verification, testbench, interview-prep
date: 2027-01-23
---

On the ZipCPU blog, Dan Gisselquist published a college student's honest reflection on an end of term FPGA project. We read it and drew out lessons for anyone doing a mini project. The explanations are our own.

## Key takeaways

- A testbench must behave like the real world
- Test even the simple modules
- Build a way to see what the hardware is doing
- Ask for debugging methods early

## Unrealistic stimulus hides bugs

The student explains that the testbenches used very short waits and button presses lasting only tens of nanoseconds. A human press lasts far longer and is noisy. A design can pass a neat test and still fail with a real finger.

Better: hold inputs for realistic times, add bounce, vary the gaps, and press at awkward moments, such as while a calculation is still running.

## Simple modules need tests too

Another lesson from the student is to test even modules that look obvious, such as number format converters. Small blocks are cheap to test completely, and a bug inside them looks like a bug everywhere else.

## See inside the hardware

The student also says nobody showed them how to get information back from the FPGA. Plan this from day one: a status LED per state, values on a display, a serial message, or an on-chip logic analyzer.

## Start simple, then connect

Test one block, then two together, then the whole design. When something breaks, you only have one new thing to suspect.

## Example scenario

**This is an illustrative example, not a real person's story.**

A team's calculator passes simulation, but on the board one key press enters the same digit several times. Their testbench never modelled bounce. After adding it, simulation shows the same fault, and they can fix it there.

## A checklist for your project

1. One testbench per module
2. Checks that report pass or fail by themselves
3. Realistic input timing
4. A reset test in the middle of activity
5. A visible status on the board

## Interview answer

"I make the testbench self-checking, drive realistic and awkward input timing, test small blocks completely before integrating, and plan how to observe the hardware."

Source: [A College Student's Response to the FPGA Design Process, ZipCPU](https://zipcpu.com/blog/2017/06/10/lost-college-student.html). Chipzo is not affiliated with the author.

## Related reading

- [UVM Phases - The Order Everything Actually Runs In](https://chipzovlsi.blogspot.com/2026/12/uvm-phases-order-everything-actually.html)
- [UVM Sequence, Sequence Item, Sequencer and Driver - Who Talks to Whom](https://chipzovlsi.blogspot.com/2026/12/uvm-sequence-sequence-item-sequencer.html)
