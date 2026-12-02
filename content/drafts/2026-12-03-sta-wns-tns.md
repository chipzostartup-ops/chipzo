---
title: WNS, TNS and What a Timing Report Hides
slug: sta-wns-tns
keyword: wns tns timing report
hook: WNS tells you the worst path. TNS tells you whether the design is actually close to closing.
cta: Save this before your next timing review; it changes how you read the summary line.
tags: sta, timing, wns, tns, interview
date: 2026-12-03
---

## Key takeaways

- **WNS** is the single most negative slack in a path group; it describes one endpoint
- **TNS** is the sum of every negative slack; it describes the size of the problem
- A design can show WNS of zero and still fail, because TNS only disappears when every endpoint is clean
- The number of violating endpoints matters as much as the magnitude of the violation
- Summary numbers are per corner, per mode and per path group, so a clean report can still hide an unconstrained path
- Fixing the worst path can increase TNS if the fix steals margin from other paths

## Two numbers, two questions

A timing report usually opens with a small block: WNS, TNS, the violating path count, and sometimes the worst slack per clock.

**WNS** answers "how bad is the worst path?" It is the minimum slack across all analysed endpoints. If the worst path has -120 ps of slack, WNS is -120 ps.

**TNS** answers "how much total violation is there?" It adds every negative slack together. Ten paths at -10 ps give the same TNS as one path at -100 ps, but they are very different designs.

WNS is a severity number. TNS is a volume number. You need both to judge a design.

## Why WNS alone lies

Suppose WNS is -15 ps. That sounds close to clean. But if two thousand endpoints are each at -14 ps, the design needs work everywhere. TNS would be roughly 28 ns, and the number of violating paths would be large.

Now suppose WNS is -200 ps but only one endpoint violates. TNS is -200 ps and the violating count is one. That is a much easier problem: one path, one local fix.

This is why experienced engineers ask for three things together: WNS, TNS, and the violating endpoint count. Any one of them alone can mislead you.

## What TNS actually measures

TNS is not a physical quantity. It is a sum of slacks, and slack is a difference between required and arrival time. Adding slacks across unrelated paths mixes different clocks, different logic depths and different margins.

That does not make TNS useless. It is a good proxy for how much optimisation effort remains. A design with TNS of -50 ps is nearly done. A design with TNS of -50 ns needs another round of synthesis or placement work.

But do not compare TNS across designs with different clock counts or different constraints. It is a relative measure within one run, not a benchmark.

## The shape of the violation matters

Two designs with the same TNS can need completely different fixes.

If the violation is concentrated in a few paths, the usual fix is local: resize a driver, move a cell, add a buffer, adjust a constraint that was wrong.

If the violation is spread across many endpoints, the cause is usually structural: too little time in the clock period, a bad floorplan, an over-constrained input, or a clock tree that has not been built yet.

Look at the distribution before you look at the worst path. The worst path tells you where to start. The distribution tells you what kind of problem you have.

## What the summary hides

The summary line is generated from analysed paths only. Several categories can be missing or misrepresented.

- **Unconstrained paths** do not appear at all. If a clock is not defined, or an input has no `set_input_delay`, the tool has nothing to check.
- **False paths and multicycle paths** are removed from the analysis by your own SDC. A clean report can be clean because you told the tool not to look.
- **Other path groups** may be disabled or weighted to zero, so their violations never reach the headline.
- **Hold, recovery and removal** checks are often reported separately from the setup summary.
- **Different modes** such as scan, test and low-power may have their own reports, and a design that closes in functional mode can fail in scan.

The headline is a filtered view. It is not a statement about the whole chip.

## Corners and modes change the answer

A single WNS number is meaningless without the corner attached. Slow corner, low voltage and high temperature usually decide setup. Fast corner, high voltage and low temperature usually decide hold.

A design might have WNS of zero at the typical corner and -80 ps at the slow corner. If you only read one report, you have only seen one version of the chip.

The same applies to modes. Functional mode, scan shift mode and test capture mode can have very different clock structures and very different worst paths. Always ask which corner and which mode produced the number.

## Fixing WNS can hurt TNS

A common mistake is to optimise only the reported worst path. You upsize a driver to fix it, and the extra load or the extra area pushes a neighbouring path over the edge. WNS improves, TNS gets worse, and the violating count goes up.

The opposite is also possible. A global change such as a different clock tree or a different placement can improve TNS a lot while barely moving WNS.

Treat the two numbers as a pair. A fix is good only if it improves the pair, or improves one without damaging the other.

## How to answer in an interview

Say this:

"WNS is the most negative slack among analysed endpoints, so it measures the worst single path. TNS is the sum of all negative slacks, so it measures how much total violation exists. WNS alone can mislead: a design can have a small WNS but thousands of failing endpoints, or a large WNS on a single path that is easy to fix. I read WNS, TNS and the violating path count together, and I check which corner, mode and path group produced them, because unconstrained or excluded paths never show up in the summary."

Then add that a fix which improves WNS but grows TNS is not a real fix.

## What to do next

Open any timing report and write down three numbers: WNS, TNS and the violating endpoint count. Then find the worst path and ask whether the violation is local to that path or shared by many.

If the report only gives you WNS, find the command that lists the worst paths and count how many are close to failing. That count is the part of the story the headline left out.
