---
title: UPF and Power Domains - Isolation, Retention and Level Shifters Explained
slug: upf-power-domains
keyword: upf power intent
hook: You cannot switch off part of a chip without adding special cells, and UPF is how you describe them.
cta: Save this before your low power design interview.
tags: low-power, upf, power-domains, isolation, interview
date: 2026-12-23
---

## Key takeaways

- A power domain is a group of logic that shares the same supply and on or off state
- UPF is a text format that describes the power intent separately from the RTL
- Isolation cells hold a known value on outputs of a domain that is switched off
- Retention registers keep state through a shutdown so the block can resume quickly
- Level shifters translate signals between domains at different voltages
- Power switches cut the supply, and they are controlled by a power management unit

## Why UPF exists

RTL describes function, not supply. Switching off a block, or running it at a lower voltage, is a
physical decision with consequences for every signal crossing its boundary.

**UPF**, the Unified Power Format, captures that decision in a separate file. The same RTL can be
simulated, synthesised and verified against the power intent, which keeps logic and power concerns apart.

## Power domains

A **power domain** is a set of instances that are powered together. A chip may have an always-on domain
for control logic and several switchable domains for CPU cores or accelerators.

The domain defines its supply nets and the state that it can be in, such as on, off or low voltage.

## The special cells

**Isolation cells** sit on outputs of a domain that can be turned off. When the domain is off, its
outputs would float and could drive random values into live logic. The isolation cell clamps the signal
to a defined zero or one.

**Retention registers** hold their value on a small always-on supply while the main supply is cut. When
the domain wakes up, the state returns, so you avoid a full reboot of that block.

**Level shifters** sit where a signal crosses between domains at different voltages. Without one, a low
voltage high level may be read incorrectly by the higher voltage block.

**Power switches** are large transistors that connect the domain to its supply. They are controlled by an
always-on controller, and turning them on needs staging to limit the in-rush current.

## What verification adds

Power-aware simulation checks that the isolation is enabled before shutdown, that retention saves and
restores correctly, and that the domain does not drive outputs while off. Static checks confirm that
every crossing has the right cell.

## How to answer in an interview

Say this:

"UPF describes power intent separately from the RTL: domains, supplies, and their states. I add
isolation cells on outputs of switched-off domains, retention registers to keep state, level shifters
between voltages, and power switches controlled by an always-on block. Then I run power-aware simulation
and static checks to confirm each crossing is correct."

## What to do next

Draw two domains, one always on and one switchable, and mark every signal crossing between them. Decide
which cells each crossing needs.
