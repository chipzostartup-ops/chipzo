---
title: DRC, LVS and ERC - The Physical Verification Checks Between You and Tapeout
slug: drc-lvs-erc
keyword: drc lvs
hook: A chip can meet timing perfectly and still be rejected by the fab, because timing is not the only gate to tapeout.
cta: Save this before your first signoff checklist.
tags: physical-design, drc, lvs, signoff, interview
date: 2026-12-21
---

## Key takeaways

- DRC checks the layout against the foundry's geometric manufacturing rules
- LVS checks that the layout implements the same circuit as the schematic or netlist
- ERC checks electrical rules such as floating nets and unconnected wells
- All three must be clean, or close to clean with waivers, before tapeout
- LVS errors are usually shorts, opens or missing devices
- Antenna and density checks belong to the same signoff family

## DRC

A **design rule check** compares the drawn shapes with a rule deck from the foundry. The rules describe
what the fab can reliably print: minimum width, minimum spacing, minimum area, enclosure of a via by
metal, and many more.

A rule is violated when geometry is too narrow, too close, or too small. Fixing it means moving or
resizing shapes. Many rules come from lithography, so the deck grows complicated at advanced nodes.

## LVS

**Layout versus schematic** extracts a netlist from the layout geometry, recognising transistors and
connections, and compares it with the intended netlist. They must match device for device and net for net.

Common failures are:

- **Shorts**: two nets that should be separate are connected by metal
- **Opens**: a net is split into pieces by a missing connection
- **Missing or extra devices**: a transistor that did not get drawn or was drawn twice
- **Size mismatches**: a transistor with a different width or length than intended

LVS passing does not mean the circuit works. It means the layout matches what you asked for.

## ERC

**Electrical rule check** looks for problems that are legal geometry but bad electrically. Examples are
floating gate inputs, wells without a tie to power, and nets with no driver. These produce unpredictable
behaviour or latch-up risk.

## How they fit together

Physical verification runs at the end of the flow, after routing and fill. Because fixing a violation can
change the layout, which can introduce new violations, the cycle repeats until the three checks and the
related ones are clean.

Waivers exist for violations that are known and safe, usually in analog or IP blocks, but each needs
foundry or owner approval. A habit of waiving instead of fixing is the shortest path to a failed chip.

## How to answer in an interview

Say this:

"DRC checks geometry against the foundry's manufacturing rules, LVS extracts a netlist from the layout
and compares it with the intended one, and ERC catches electrical issues like floating nets or untied
wells. All three run at signoff and repeat after every fix, and I only waive violations with a written
reason."

## What to do next

Find an open-source PDK rule deck and read the metal1 spacing rule. Knowing one rule in detail makes the
whole category concrete.
