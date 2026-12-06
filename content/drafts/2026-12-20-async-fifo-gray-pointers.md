---
title: Asynchronous FIFO - Why the Pointers Are Gray Coded and How Full and Empty Work
slug: async-fifo-gray-pointers
keyword: asynchronous fifo
hook: Passing a binary counter across clock domains is a bug. Passing a Gray counter is the entire design.
cta: Save this, because the async FIFO is the classic CDC design question.
tags: cdc, fifo, gray-code, rtl, interview
date: 2026-12-20
---

## Key takeaways

- An async FIFO moves data between two unrelated clocks using a shared memory
- Write and read pointers live in different domains and must be compared across them
- Binary pointers can change several bits at once, so a synchroniser can capture a wrong value
- Gray code changes only one bit per increment, so a sampled pointer is off by at most one count
- Full is detected in the write domain and empty in the read domain, each using a synchronised remote pointer
- A stale pointer only makes the flags pessimistic, never wrong

## The problem

The writer and the reader run on different clocks, so neither can look at the other's counter directly.
They need to know how many entries are in use, which requires comparing the two pointers.

Sending a pointer across the boundary goes through a two-flop synchroniser per bit. If the pointer is
binary, moving from 0111 to 1000 changes four bits at once. The synchronisers may capture each bit at
different times, and the receiver can see a value like 1111 that was never valid.

## Gray code

A Gray code counter changes exactly one bit per step. When it is sampled in the middle of a change, the
receiver sees either the old value or the new one. Both are real, so the error is at most one count.

So the design keeps a binary pointer for addressing the memory and also a Gray version for crossing the
boundary. The Gray pointer is registered before it crosses so that the synchroniser input is glitch-free.

## Empty and full

Each side compares its own pointer with the other side's synchronised pointer.

- **Empty** is detected in the read domain. The FIFO is empty when the read pointer equals the
  synchronised write pointer.
- **Full** is detected in the write domain. The FIFO is full when the write pointer has wrapped around
  once more than the read pointer. With Gray code that means the top two bits are inverted and the rest
  are equal.

To tell full from empty, each pointer carries one extra bit beyond what addressing needs.

## Why stale values are safe

The synchronised pointer is a few cycles old. The write side thinks the read pointer is behind where it
really is, so it may report full a little early. The read side may report empty a little early too.

Both errors are on the safe side. You lose a little throughput, but you never overwrite unread data and
never read an empty location.

## Sizing

Depth depends on the burst length, the two clock rates and the synchroniser latency. Round up to a
power of two: a standard Gray pointer only changes one bit at the wrap from the last count back to zero
when the depth is a power of two.

## How to answer in an interview

Say this:

"An async FIFO crosses write and read pointers between clock domains. Binary pointers can change several
bits together and be captured wrongly, so I convert to Gray code, which changes one bit at a time, and
pass it through two-flop synchronisers. Empty is checked in the read domain and full in the write domain,
using one extra pointer bit, and stale pointers only make the flags conservative."

## What to do next

Write out a 3-bit Gray sequence and a 3-bit binary sequence side by side and count the bit changes at
each step. Then try the full condition for a 4-deep FIFO on paper.
