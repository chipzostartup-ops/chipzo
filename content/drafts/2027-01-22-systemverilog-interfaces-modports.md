---
title: SystemVerilog Interfaces and Modports - Connect Blocks Without Port Chaos
slug: systemverilog-interfaces-modports
keyword: systemverilog interface modport
hook: Adding one signal to a bus should not mean editing ten port lists.
cta: Save this for your next interview.
tags: verification, rtl, testbench, interview
date: 2027-01-22
---

## Key takeaways

- An interface groups related signals into one object
- A modport gives each side its directions
- Clocking blocks control testbench sampling and driving
- Interfaces can hold assertions for the protocol

## Example

```
interface bus_if(input logic clk);
  logic       valid, ready;
  logic [7:0] data;

  modport master(output valid, data, input ready);
  modport slave (input  valid, data, output ready);
endinterface
```

The master and slave modules each take one port of this type.

## Where it helps verification

A protocol rule, such as data staying stable while `valid` is high and `ready` is low, can be written once inside the interface and checked wherever it is used.

## Example scenario

**This is an illustrative example, not a real person's story.**

A protocol gains a new signal late in a project. One team edits many port lists and misses a connection. A team using an interface adds the signal in one place and updates the modports.

## Interview answer

"An interface bundles signals and protocol behaviour. Modports set direction from each side, and clocking blocks avoid testbench races."

## Related reading

- [SystemVerilog Assertions - Immediate vs Concurrent in Plain English](https://chipzovlsi.blogspot.com/2026/12/systemverilog-assertions-immediate-vs.html)
- [UVM Phases - The Order Everything Actually Runs In](https://chipzovlsi.blogspot.com/2026/12/uvm-phases-order-everything-actually.html)
