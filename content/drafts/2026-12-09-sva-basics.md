---
title: SystemVerilog Assertions - Immediate vs Concurrent in Plain English
slug: sva-basics
keyword: systemverilog assertions
hook: An assertion is a test that runs on every clock, not a test you remember to write.
cta: Save this. Assertions are the fastest way to look senior in a verification interview.
tags: systemverilog, sva, verification, assertions, interview
date: 2026-12-09
---

## Key takeaways

- Immediate assertions are procedural checks that run where they are written
- Concurrent assertions describe behaviour over time and sample on a clock
- `|->` means the consequence must hold in the same cycle; `|=>` means the next cycle
- `$rose`, `$fell`, `$stable` and `$past` are the building blocks
- `bind` attaches assertions to a module without editing its source
- `cover property` proves the scenario actually happened, not just that it did not fail

## Immediate assertions

An immediate assertion is a statement inside a procedural block. It checks a condition at that point in simulation.

```systemverilog
always @(posedge clk) begin
  assert (!(req && ack)) else $error("req and ack at the same time");
end
```

If the condition is false, the simulator reports an error immediately. There is no concept of "next cycle" unless you write it.

Immediate assertions are useful for local invariants: a one-hot check, a range check, a handshake rule that must hold in the current cycle.

## Concurrent assertions

A concurrent assertion is a property that is evaluated over time, sampled on a clock.

```systemverilog
property p_req_ack;
  @(posedge clk) disable iff (!rst_n)
    req |=> ack;
endproperty

assert property (p_req_ack);
```

This says: if `req` is high on a clock edge, then `ack` must be high on the next edge. The assertion lives outside procedural code and runs for the whole simulation.

Concurrent assertions are the ones people mean when they say "SVA". They can describe sequences, delays, repetitions and causality.

## The two operators you must not confuse

- `|->` is overlapping implication: if the antecedent holds, the consequent must hold in the **same** cycle
- `|=>` is non-overlapping implication: the consequent must hold in the **next** cycle

`req |-> ack` means "req and ack together". `req |=> ack` means "req now, ack next". Mixing them up is the most common SVA bug in interviews.

## The helper functions

- `$rose(sig)` is true when the signal went from 0 to 1 on this edge
- `$fell(sig)` is true when it went from 1 to 0
- `$stable(sig)` is true when it did not change
- `$past(sig, n)` is the value n cycles ago

These let you write properties without building a delay chain by hand.

## Bind, and why it matters

`bind` attaches an assertion module to a design module without modifying the design.

```systemverilog
bind fifo fifo_assertions u_assertions (.*);
```

This is how verification teams add checks to RTL they do not own. It keeps the design clean and lets assertions live in a separate file that can be enabled or disabled.

## Cover properties

An assertion proves that something bad never happens. A cover property proves that something good actually happened.

```systemverilog
cover property (@(posedge clk) req ##1 ack);
```

If the cover never fires, your test never exercised the scenario. That is a coverage hole, not a pass.

## How to answer in an interview

Say this:

"Immediate assertions are procedural checks in the current cycle. Concurrent assertions sample on a clock and describe behaviour over time. `|->` requires the consequence in the same cycle, `|=>` in the next. I use `$rose`, `$past` and `$stable` to express edges, and `bind` to attach checks without editing the DUT. I also write cover properties, because a passing assertion does not prove the scenario ran."

Then write one property for a request-acknowledge handshake. That is enough.

## What to do next

Pick one interface in your design and write three properties: a handshake rule, a stability rule, and a cover for the normal transaction. Run them on an existing test. The first failure is usually a real bug or a wrong assumption, and both are worth knowing.
