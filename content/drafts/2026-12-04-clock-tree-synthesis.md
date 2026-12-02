---
title: Clock Tree Synthesis - Where Skew Budgets Actually Break
slug: clock-tree-synthesis
keyword: clock tree synthesis skew
hook: CTS does not create skew margin. It spends a budget that was set long before the clock tree existed.
cta: Save this; it explains why a clean CTS log can still leave you with failing paths.
tags: cts, clock, skew, timing, interview
date: 2026-12-04
---

## Key takeaways

- CTS builds a buffer and inverter tree so every clock sink sees a similar delay
- **Local skew** between related flops matters more than the total insertion delay of the tree
- The skew budget is decided at floorplan and constraint time; CTS can only work inside it
- Unbalanced leaf loads, clock gating cells and generated clocks are the usual places the budget breaks
- Useful skew is applied during CTS and must be checked against hold on every shared branch
- A clock tree that meets skew can still fail timing because of transition, OCV or crosstalk

## What CTS actually builds

Before CTS, the clock is an ideal network. The tool assumes every flop sees the edge at the same instant. That assumption is useful for early synthesis, but it is not true in silicon.

**Clock tree synthesis** replaces the ideal clock with real buffers and wires. It inserts drivers, balances branches, and tries to make the delay from the clock source to each sink as equal as possible.

The output of CTS is a clock network with an **insertion delay** at every sink. The difference between two sinks is the **skew** between them.

## Local skew versus insertion delay

Insertion delay is how long the clock takes to reach a flop from the source. It can be hundreds of picoseconds and that is fine, as long as it is similar everywhere.

Skew is the difference in arrival time between two sinks that talk to each other. A tree with 400 ps of insertion delay and 20 ps of skew is usually better than a tree with 100 ps of delay and 80 ps of skew.

This is why CTS reports both numbers. A large insertion delay costs power and makes the clock harder to distribute, but it does not directly fail a setup check. Skew does.

## Where the budget breaks

The skew budget is not a single number the CTS tool invents. It comes from the timing constraints, the clock frequency, the OCV derates and the architecture. CTS tries to meet it, and it breaks in predictable places.

### Unbalanced leaf loads

A branch that drives forty flops and a branch that drives four flops need different buffering to match. If the tool cannot balance them, the lightly loaded branch arrives early and the heavily loaded branch arrives late.

Large fanout cells, spare flops and test logic added late all change the leaf count after the tree was planned.

### Clock gating cells

An **integrated clock gating cell** sits in the clock path and adds delay. If gating is inserted on some branches and not others, those branches drift apart. The enable path also has its own timing check, which is separate from skew.

Gating is necessary for power, but it has to be planned before CTS, not patched after.

### Generated and divided clocks

A divided clock, a multiplexed clock or a clock from another block creates a new root. Skew between two roots is not something a single tree can fix. It becomes a constraint problem, and it is often handled with clock groups or explicit balancing.

### Long routes and floorplan distance

Two flops on opposite sides of the die cannot share a short balanced branch. The tool adds buffers, but every buffer adds delay and variation. A bad floorplan turns a skew problem into a routing problem.

## Useful skew is a budget decision

**Useful skew** deliberately makes one branch arrive later or earlier than another to help a failing path. It is applied during CTS by adjusting the target delay at specific sinks.

The benefit is real: a late capture clock gives a setup path more time. The cost is also real: the same branch feeds other paths, and the delayed clock may now violate hold on a short path.

So useful skew is not free margin. It is borrowed margin, and the loan is repaid somewhere else on the same clock net.

## What to check after CTS

Do not stop at the skew number in the log. Check these:

- **Transition time** at every sink. A slow clock edge eats margin and increases OCV sensitivity.
- **Insertion delay spread** across the whole tree, not just the reported worst pair.
- **Hold violations** introduced by useful skew, especially on short register-to-register paths.
- **Clock gating checks**, including enable setup and the gating cell's own delay.
- **Crosstalk** on clock nets, which can shift an edge after CTS reports are generated.
- **NDR usage**: non-default rules with double width and double spacing reduce resistance and coupling on clock routes.

A tree can pass skew and still fail timing because one of these is wrong.

## Why crosstalk and OCV arrive later

CTS is usually run before final routing. The delays it reports are estimates. After routing, coupling capacitance and layer assignment change the real delay, and **on-chip variation** derates make the early and late versions of the same cell differ.

That is why a clock tree is often re-optimised after routing. The skew budget has to survive not just the tree, but the uncertainty around it.

## How to answer in an interview

Say this:

"CTS replaces the ideal clock with a real buffer tree and tries to equalise arrival time at every sink. The important number is local skew between related flops, not total insertion delay. The budget comes from the clock period, OCV and the constraints, and CTS breaks it when leaf loads are unbalanced, clock gating is uneven, generated clocks create new roots, or the floorplan forces long routes. Useful skew can help setup but must be checked for hold on the same branch. After CTS I check transition, insertion spread, hold and gating checks, not just the skew number."

Then mention that clock nets usually get non-default routing rules to control resistance and coupling.

## What to do next

Take a CTS report and find the two sinks with the largest arrival difference. Trace them back to their common branch point and ask why the loads differ.

Then pick one useful-skew adjustment and list every path that shares the delayed branch. If you cannot list them, you do not yet know what the skew cost.
