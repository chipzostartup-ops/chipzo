---
title: Lessons From an FPGA Mentor's Rules for Beginners
slug: lessons-from-fpga-beginner-rules
keyword: fpga rules for beginners
hook: Most beginner FPGA bugs repeat. Here is how to avoid several of them.
cta: Save this for your next interview.
tags: rtl, verification, cdc, interview
date: 2027-01-09
---

Dan Gisselquist, who writes the ZipCPU blog, published a list of rules for new FPGA designers after helping many students on online forums. We read it and wrote down what a beginner can take from it. The explanations below are our own.

## Key takeaways

- Keep a first design on one clock
- Bring outside signals in through synchronizers
- Simulate before you touch the board
- Plan how you will see inside the FPGA

## One clock, one edge

The first group of rules asks beginners to use a single clock and not to treat other signals, such as a button, as a clock.

Why it matters: every extra clock creates a crossing that has to be designed and checked. A button bounces and has no fixed relation to your system clock. A safer pattern is to sample the button with the system clock, debounce it, and use the result as an enable.

## Synchronize what comes from outside

External inputs can change at any moment. Pass them through two flip-flops before your logic uses them. This lowers the chance of metastability spreading. It does not make a multi-bit bus safe by itself.

## Reset advice

The list advises beginners against asynchronous resets. This is advice for simple FPGA designs. Many ASIC flows do use asynchronous assertion with synchronous release, so follow the reset style of your project and be able to explain it.

## Simulation first

On hardware you can see very few signals. In simulation you can see all of them. Build a test for each block, keep those tests, and run them again after every change. Then test the blocks together.

## Think about debugging early

Decide how information will come back from the FPGA: a serial port, a few LEDs, a logic analyzer core. Test that path too, because a broken debug tool wastes hours.

## Code habits

Two habits from the list apply to every language. Give constants a name instead of scattering unexplained numbers, and write a block once, test it well and reuse it.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher clocks a counter directly from a push button. One press sometimes adds three. Moving the counter to the system clock and using a debounced, one-cycle pulse as the enable makes it count once per press.

## Try this week

Build a counter that steps once per button press, on a single clock. Write a testbench that imitates a bouncing button.

## Interview answer

"I keep one clock where possible, synchronize external inputs, simulate each block with its own test, and plan debug visibility before going to hardware."

Source: [Dan Gisselquist, Rules for new FPGA designers](https://zipcpu.com/blog/2017/08/21/rules-for-newbies.html). Chipzo is not affiliated with the author.

## Related reading

- [Latch vs Flip-Flop — Why "A Latch Is Just a Bad Flip-Flop" Fails Interviews](https://chipzovlsi.blogspot.com/2026/11/latch-vs-flip-flop-why-latch-is-just.html)
- [RTL Design vs Verification — How to Pick the Right Side](https://chipzovlsi.blogspot.com/2026/11/rtl-design-vs-verification-how-to-pick.html)
