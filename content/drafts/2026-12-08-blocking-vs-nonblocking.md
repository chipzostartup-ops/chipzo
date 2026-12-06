---
title: Blocking vs Non-Blocking in Verilog - The Race You Create Yourself
slug: blocking-vs-nonblocking
keyword: blocking vs nonblocking verilog
hook: "=" and "<=" are not style choices. One of them creates a race in your own simulation.
cta: Save this. It is the first thing a reviewer checks in your RTL.
tags: verilog, systemverilog, rtl, simulation, interview
date: 2026-12-08
---

## Key takeaways

- Blocking assignment (`=`) updates the variable immediately, in procedural order
- Non-blocking assignment (`<=`) schedules the update for the end of the current time step
- Use non-blocking for sequential logic: `always @(posedge clk)`
- Use blocking for combinational logic: `always @*`
- Blocking assignments on signals that other clocked blocks read cause races and simulation-synthesis mismatch
- The classic two-flop swap is the example to memorise

## What blocking actually does

A blocking assignment executes in the order it is written. The next line sees the new value.

```verilog
always @(posedge clk) begin
  a = b;
  c = a;
end
```

After a clock edge, `a` takes the old value of `b`, and then `c` takes the **new** value of `a`. So `c` gets `b`. That is two flops in series only if you meant it that way; here it behaves like one flop feeding both outputs.

The name "blocking" means it blocks the rest of the block until the assignment is done.

## What non-blocking actually does

A non-blocking assignment schedules the update, then moves on. All right-hand sides are evaluated with the values from before the clock edge.

```verilog
always @(posedge clk) begin
  a <= b;
  c <= a;
end
```

Now `c` gets the **old** value of `a`. That is a real two-stage shift register. This is what you want for sequential logic.

The name "non-blocking" means it does not block the rest of the block; the updates land at the end of the time step.

## The rule, and why it exists

The rule is simple:

- Sequential logic: `always @(posedge clk)` uses `<=`
- Combinational logic: `always @*` uses `=`

The reason is simulation semantics. A flip-flop samples all of its inputs at the clock edge and updates its outputs after the edge. Non-blocking assignment models that. Blocking assignment models a chain of immediate updates, which is not how a flop behaves.

If you use blocking in a sequential block, the order of statements changes the hardware. That is a race in the simulator and a mismatch with synthesis.

## Where people get caught

The most common mistake is using a blocking assignment on a signal that another clocked block reads:

```verilog
always @(posedge clk) a = d;    // blocking
always @(posedge clk) q <= a;   // reads a
```

Both blocks trigger on the same edge. If the first runs first, `q` gets the new `a`; if the second runs first, `q` gets the old `a`. The simulator is allowed to pick either, while the synthesized hardware always behaves like the old value. That is a race and a simulation-synthesis mismatch. Some tools warn; many do not.

A local temporary such as `temp = a & b; q <= temp;` inside a single clocked block is legal and synthesizes fine, as long as `temp` is not read anywhere else.

The second mistake is using `<=` in a combinational block. It can hide a sensitivity-list bug and produce latches or simulation-order surprises.

## How to answer in an interview

Say this:

"Blocking updates immediately and is used for combinational logic. Non-blocking schedules the update at the end of the time step and is used for sequential logic, because it models a flop sampling all inputs at the edge. Blocking assignments on signals read by other clocked blocks create order-dependent simulation and a possible synthesis mismatch. The classic example is a two-flop shift register, where `c <= a` must see the old `a`."

Then write the two versions of the swap on the board. That is the whole answer.

## What to do next

Run lint on your RTL and look for blocking assignments inside `always @(posedge ...)`. Fix them one block at a time, then re-run the same tests. If the behaviour changes, you just found a real bug that simulation was hiding.
