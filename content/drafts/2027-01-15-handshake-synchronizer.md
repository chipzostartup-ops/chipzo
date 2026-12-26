---
title: Handshake Synchronizer - Moving Multi-Bit Data Across Clock Domains
slug: handshake-synchronizer
keyword: handshake synchronizer cdc
hook: Two flip-flops are fine for one bit. On a data bus they can deliver a value that never existed.
cta: Save this for your next interview.
tags: cdc, synchronizer, rtl, interview
date: 2027-01-15
---

## Key takeaways

- Synchronizing each bit of a bus separately can mix old and new bits
- A handshake synchronizes only the control signals
- Data is held stable while the receiver samples it
- It is reliable but slow

## The sequence

1. Source places data on the bus and raises `req`
2. `req` passes through a two flip-flop synchronizer in the destination domain
3. Destination captures the data, which has been stable all along, and raises `ack`
4. `ack` is synchronized back to the source
5. Source drops `req`, destination drops `ack`, and the next transfer can start

## When to choose it

Use a handshake for occasional transfers such as configuration values. For a continuous stream, use an asynchronous FIFO, which has much higher throughput.

## What to check

The source must not change the data until the acknowledge returns. Add an assertion for that, and run a CDC tool on the whole crossing.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher puts two flip-flops on each bit of an 8-bit bus. Simulation passes, but on hardware the receiver sometimes reads a wrong value. Holding the data stable and synchronizing only the request fixes the idea behind the design.

## Interview answer

"For a multi-bit bus I hold the data stable and synchronize a request and acknowledge. For high throughput I use an async FIFO instead."

## Related reading

- [Metastability - Why One Flip-Flop Is Never Enough](https://chipzovlsi.blogspot.com/2026/12/metastability-why-one-flip-flop-is.html)
- [Asynchronous FIFO - Why the Pointers Are Gray Coded and How Full and Empty Work](https://chipzovlsi.blogspot.com/2026/12/asynchronous-fifo-why-pointers-are-gray.html)
