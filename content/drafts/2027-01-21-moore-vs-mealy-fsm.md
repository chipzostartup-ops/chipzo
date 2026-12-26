---
title: Moore vs Mealy - Choosing the Right State Machine
slug: moore-vs-mealy-fsm
keyword: moore vs mealy fsm
hook: One machine looks only at its state. The other also looks at the inputs right now.
cta: Save this for your next interview.
tags: rtl, verilog, interview
date: 2027-01-21
---

## Key takeaways

- Moore outputs depend only on the current state
- Mealy outputs depend on the current state and the inputs
- Mealy often needs fewer states and reacts in the same cycle
- Moore outputs are less exposed to input glitches

## Example: detect the sequence 11

A Moore detector needs three states: nothing seen, one 1 seen, and two 1s seen. The output is high in the third state, one cycle after the second 1 arrives.

A Mealy detector needs two states. When it is in the "one 1 seen" state and the input is 1, the output goes high immediately.

## Trade-offs

Mealy is faster to respond, but the output can glitch with the input and adds a combinational path from input to output. That path can make timing harder across blocks. Registering the Mealy output removes the glitch and costs one cycle.

## Coding tip

Keep the state register in one `always_ff` block and next-state logic in an `always_comb` block with a default assignment.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher converts a Moore detector to Mealy to save one cycle. The output now changes whenever the input wiggles between clock edges. Registering the output removes that, at the cost of the saved cycle.

## Interview answer

"Moore output is a function of state, Mealy of state and input. I pick Mealy for fewer states and faster response, and Moore or a registered output for clean timing."

## Related reading

- [Latch vs Flip-Flop — Why "A Latch Is Just a Bad Flip-Flop" Fails Interviews](https://chipzovlsi.blogspot.com/2026/11/latch-vs-flip-flop-why-latch-is-just.html)
- [RTL Design vs Verification — How to Pick the Right Side](https://chipzovlsi.blogspot.com/2026/11/rtl-design-vs-verification-how-to-pick.html)
