---
title: UVM Sequence, Sequence Item, Sequencer and Driver - Who Talks to Whom
slug: uvm-sequence-vs-item
keyword: uvm sequence
hook: Four classes handle every transaction in a UVM testbench, and interviewers expect you to draw them in order.
cta: Save this and draw it from memory.
tags: uvm, verification, sequence, systemverilog, interview
date: 2026-12-22
---

## Key takeaways

- A sequence item is one transaction: a data object with fields and constraints
- A sequence is a list of items, or a scenario that produces them in an order
- The sequencer arbitrates and passes items from sequences to the driver
- The driver turns an item into pin-level activity on the interface
- Sequences are not components, so they are created and started at run time
- Reusable stimulus lives in sequences, not in the driver

## The objects

A **sequence item** extends uvm_sequence_item and holds the fields of one transaction, such as address,
data and a write flag. It carries the constraints that keep its random values legal.

A **sequence** extends uvm_sequence and defines a body task. In the body it creates items, randomises
them, and sends them to the sequencer. A sequence can start other sequences, which is how you build
complex scenarios from simple pieces.

## The components

The **sequencer** is a component that sits between sequences and the driver. Several sequences can run on
one sequencer, and it decides which item goes next, using an arbitration policy.

The **driver** is also a component. It asks the sequencer for the next item, converts it to signal
changes on the virtual interface, and then tells the sequencer that it is done.

## The handshake

The flow for each item is: the sequence requests the sequencer, the sequencer grants it, the sequence
sends the item, the driver gets it, drives the interface, and signals completion.

In code this appears as start_item and finish_item in the sequence, and get_next_item and item_done in
the driver.

## Why the split matters

Because the driver only knows how to apply one item, it never changes when you write new tests.
Because sequences know nothing about pins, they work across different interfaces. The same sequence can
drive a block-level testbench and a full-chip one, if the item type matches.

This separation is also why tests are short. A test usually just chooses which sequence to start on
which sequencer.

## How to answer in an interview

Say this:

"A sequence item is one transaction, and a sequence generates items in a scenario. The sequencer
arbitrates between sequences and hands items to the driver, which converts them into pin activity on the
interface. Sequences are objects started at run time, while the driver and sequencer are components, so
stimulus stays reusable and independent of signals."

## What to do next

Write a three-item sequence for a simple write and read bus. Then write down who calls what in order,
from start_item to item_done.
