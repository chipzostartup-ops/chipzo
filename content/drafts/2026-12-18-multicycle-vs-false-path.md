---
title: Multicycle Path vs False Path - The Exceptions That Can Hide a Real Bug
slug: multicycle-vs-false-path
keyword: multicycle path false path
hook: Every timing exception you write is a promise to the tool, and a wrong promise passes signoff and fails in silicon.
cta: Save this before you write your next SDC exception.
tags: sta, sdc, multicycle, false-path, interview
date: 2026-12-18
---

## Key takeaways

- A false path is a path that can never be sensitised, so the tool should not time it
- A multicycle path is a real path that is allowed more than one clock cycle
- Both are written in SDC and both remove checks, so mistakes hide real failures
- A multicycle setup exception also needs a matching hold exception
- Asynchronous and mutually exclusive paths are the usual false path cases
- Every exception needs a written reason that an engineer can review

## Why exceptions exist

By default the tool assumes every path starts and ends on the same clock and must finish in one cycle.
Real designs break that assumption in a few well-known ways, and exceptions tell the tool where.

## False path

A **false path** is a path that exists in the netlist but is never used in a way that matters. Static
timing analysis cannot see logic values, so it times the path anyway and reports a violation you cannot
fix.

Typical cases are paths between unrelated asynchronous clock domains, which are handled by
synchronisers, static configuration registers that never change while running, and multiplexer inputs
that are never selected together.

The SDC is a set_false_path between the start and end points. It removes setup and hold checking
completely on that path.

## Multicycle path

A **multicycle path** is a real path whose data is only captured every N cycles. The design guarantees
that the capture flop ignores the value until it has had time to settle.

The SDC is set_multicycle_path N with the setup option. This moves the capture edge N cycles later,
which gives the path N clock periods instead of one.

The hold check needs care. Moving setup by N moves the default hold check too, so you also write a hold
exception with N minus 1. Forgetting that line is the most common multicycle mistake, and it creates a
hold violation that looks unrelated.

## The danger

An exception does not fix a path. It silences a check. If the path really can be exercised, a false
path exception hides a real failure, and the chip fails on the bench.

Treat each exception as a design claim. For a multicycle path, the RTL must enforce that data is held
for N cycles, with an enable or a counter. For a false path, you must be able to say why the path is
never active.

## How to answer in an interview

Say this:

"A false path can never be sensitised, so I tell the tool to skip it. A multicycle path is real but the
data is captured every N cycles, so I give it N periods for setup and move the hold check back by N
minus 1. Both remove checks, so each needs a justification and an RTL guarantee."

## What to do next

Review an SDC file and find every exception. For each one, write one sentence saying which RTL
behaviour makes it safe. Anything you cannot justify is a bug waiting to happen.
