---
title: OCV, AOCV and POCV - Why Timing Analysis Adds Pessimism on Purpose
slug: ocv-derating-aocv
keyword: ocv derating
hook: Two identical gates on the same die do not have the same delay, and timing signoff has to assume the worst.
cta: Save this for the next time someone asks why your slack is so conservative.
tags: sta, ocv, aocv, pocv, interview
date: 2026-12-19
---

## Key takeaways

- On-chip variation means identical cells on one die run at slightly different speeds
- Flat OCV applies one derate to every path, which is simple and very pessimistic
- AOCV derates by logic depth and distance, because variation averages out over many stages
- POCV models each cell delay as a statistical distribution instead of a single number
- Derating slows the launch path and speeds the capture path for setup, and the opposite for hold
- Common clock path pessimism removal stops you from double-penalising the shared clock

## Why variation exists

A corner such as slow-slow describes the whole die. But within one die, local differences in doping,
lithography and temperature give each cell a slightly different delay. This is **on-chip variation**.

If analysis ignored it, a path could pass signoff and fail because its launch cell was a little slower
and its capture cell a little faster than the corner predicted.

## Flat OCV

The first approach is a **derate**: multiply launch path delays by a number above 1 and capture path
delays by a number below 1 for setup. For hold the signs reverse.

It is easy to apply and safe, but it assumes every cell is at the extreme at once. A deep path of twenty
gates is very unlikely to have all twenty cells slow together, yet flat OCV penalises it as if it were.

## AOCV

**Advanced OCV** makes the derate depend on logic depth and physical distance. A long path averages out
random variation, so it gets a smaller derate. A short path with one cell has no averaging and gets a
larger one.

The tool reads these values from tables in the library. The result is less pessimism where the
statistics justify it, which means fewer wasted fixes.

## POCV

**Parametric OCV** goes a step further. Each cell delay has a mean and a sigma. The tool combines them
statistically along the path, so the margin follows real variation rather than a table lookup. It is
more accurate and more expensive to characterise.

## Common path pessimism

The launch and capture clock paths often share cells before they split. A derate that slows the launch
side and speeds the capture side would treat the same cell as both slow and fast, which is physically
impossible. **CPPR** removes that false pessimism for the shared part of the clock tree.

## How to answer in an interview

Say this:

"On-chip variation means cells on the same die differ in delay. Flat OCV applies one derate everywhere
and is pessimistic. AOCV derates by depth and distance because long paths average out, and POCV treats
each delay statistically. Derates slow the data and speed the capture clock for setup, reversed for hold,
and CPPR removes the pessimism on the shared clock path."

## What to do next

Take a path with 20 stages and a path with 2 stages. Guess which one should get the larger AOCV derate,
then check the answer against the reasoning above.
