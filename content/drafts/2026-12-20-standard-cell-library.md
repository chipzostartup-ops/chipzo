---
title: What Is a Standard Cell and Why Every Chip Is Built From a Library of Them
slug: standard-cell-library
keyword: standard cell in vlsi
hook: A modern chip has hundreds of millions of gates, and almost all of them are copies of a few hundred pre-drawn cells.
cta: Save this if you are new to physical design.
tags: standard-cell, physical-design, libraries, vlsi, interview
date: 2026-12-20
---

## Key takeaways

- A standard cell is a pre-designed logic gate or flop with a fixed height and variable width
- Fixed height lets cells sit in rows so the power rails line up automatically
- The library ships several views: timing, layout, abstract and functional
- The same function comes in many drive strengths and threshold voltages
- Synthesis picks cells from the library, and placement arranges them in rows
- The library is characterised per process corner, which is why timing has corners

## The idea

Drawing every transistor of a large design by hand is impossible. The standard cell approach splits the
problem: a foundry or library vendor draws a set of gates once, and design tools assemble them.

Each cell has the same height and a width that depends on its complexity. The height is the **row
height**, and the cells are placed side by side along rows. Power and ground rails run along the top and
bottom of each row, so adjacent cells connect to power just by touching.

## What is in a library

A cell comes with several views:

- **Liberty timing view**: delay, power and constraints as tables over input slew and output load
- **Layout view**: the actual geometry for the fab
- **Abstract view**: just the boundary and pin locations, used by the router
- **Functional view**: a Verilog model for simulation

Synthesis reads the timing view, placement and routing read the abstract view, and signoff reads the
layout.

## One function, many versions

A NAND gate does not come in one version. The library has several **drive strengths**, from small to
large. A bigger cell drives more load faster and uses more area and power.

Libraries also come in several **threshold voltage** flavours. Low Vt cells are fast and leaky, high Vt
cells are slow and frugal. The tools mix them to meet timing with the least power.

There are also special cells: flops, latches, clock buffers, clock gates, level shifters, isolation
cells, tie cells and fillers. Fillers and decap cells fill the empty gaps in the rows so power rails and
wells stay continuous.

## Why it connects to corners

The numbers in the timing view are measured at a specific process, voltage and temperature. The vendor
characterises the same library at several of those combinations, so analysis can check the worst cases.

## How to answer in an interview

Say this:

"A standard cell is a pre-drawn gate with a fixed height and variable width, placed in rows so the power
rails abut. The library provides timing, layout, abstract and functional views, and each function comes
in multiple drive strengths and Vt flavours. Synthesis chooses cells, and the tools pick drive and Vt to
balance timing and power."

## What to do next

Open any Liberty file and find a NAND2 cell. Compare its area and delay at two drive strengths and
decide when you would pay for the bigger one.
