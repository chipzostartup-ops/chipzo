---
title: What Freshers Can Learn From a 10-Year Physical Design Engineer
slug: lessons-from-a-physical-design-engineer
keyword: physical design preparation for freshers
hook: A list of interview topics can become a study plan.
cta: Save this for your next interview.
tags: physical-design, sta, interview-prep, career
date: 2027-01-02
---

Gautam, a physical design engineer with more than ten years of experience, keeps a public site of interview questions. On the About page he says it is the kind of resource he would have liked while preparing, and that it is meant for understanding rather than memorising answers.

We used his topic list as a starting point. The explanations and advice below are our own.

## Key takeaways

- Physical design is one connected flow, so a problem seen late often starts early
- For every term, be able to say what it is, why it happens and how you fix it
- Timing is where most follow-up questions go
- Short daily practice aloud beats one long reading session

## Lesson 1: Learn the whole flow

His questions are grouped by stage, from pre-PnR to physical verification. Here is what each major stage is for, in plain words.

**Pre-PnR checks.** Before placing anything, confirm that the netlist, libraries, technology files and timing constraints are complete and consistent. A missing clock definition found now takes minutes to fix. Found after routing, it can cost days.

**Floorplan.** You decide the die or block size, where the macros sit and where the pins go. A poor floorplan creates narrow channels and long paths that no later tool setting fully repairs.

**Power planning.** Rings, straps and rails bring supply to every cell. Too little metal causes voltage drop. Too much takes away routing space.

**Placement.** Standard cells get legal locations. The tool tries to keep connected cells close while leaving enough room for wires.

**Clock tree synthesis.** Buffers and inverters are added so the clock reaches all registers with controlled skew, latency and transition.

**Routing.** Nets are turned into real metal shapes that obey design rules. After this, parasitics are extracted and timing is checked again with more accurate numbers.

**Signoff.** Static timing analysis, signal integrity, power integrity, DRC and LVS decide whether the design can go to manufacturing.

A good self-test: for each stage, say one input, one output and one common problem.

## Lesson 2: Ask why, then how

Interviewers rarely stop at a definition. Practise answering in three steps.

Take **congestion**. What is it? Routing demand is higher than the available tracks. Why does it happen? High local density, pin-crowded cells or narrow gaps between macros. How do you fix it? Change the floorplan, add blockages or cell padding, or restructure the logic.

Take **a hold violation**. What is it? New data reaches the capture register too soon and disturbs the value being captured. Why does it happen? The data path is very short, or the capture clock arrives later than the launch clock. How do you fix it? Add delay on the data path, then confirm that setup still passes. Lowering the clock frequency does not help, because hold is checked at the same edge.

If you can do this for ten terms, you can handle most follow-up questions on them.

## Lesson 3: Understand variation

Cells on one chip do not all behave identically. Voltage, temperature and manufacturing differences make some faster and some slower. Timing analysis has to allow for this.

**OCV** applies a fixed derate to delays. It is simple, but it can be too pessimistic on long paths, where random differences tend to average out.

**AOCV** uses derate tables that depend on factors such as logic depth and distance, so it is less pessimistic than a single number.

**POCV** treats each cell delay statistically, with a mean and a variation, and combines them along the path. It models the effect more closely and needs library data that supports it.

Try explaining these three to a friend in one minute. If you get stuck, you have found your next topic.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher is asked how to fix a setup violation and answers "upsize the cell". The interviewer asks what happens if the delay is mostly on a long wire. The fresher has no answer. A stronger reply begins with reading the report: find whether cell delay or net delay dominates, then choose buffering, better placement, a different layer, resizing or a logic change.

## A simple two-week plan

1. Days 1 to 3: draw the flow from memory and fill in inputs and outputs
2. Days 4 to 6: floorplan, power and placement, with one problem and fix for each
3. Days 7 to 9: clock tree and routing
4. Days 10 to 12: setup, hold, constraints and variation
5. Days 13 and 14: answer questions aloud without notes and mark the weak ones

## Common mistakes to avoid

- Reciting commands without knowing what problem they solve
- Saying a fix without saying what it might break
- Claiming tool or project experience you cannot explain in detail

## What to do next

Pick three questions today. Answer them aloud, check your answers against a textbook or tool documentation, and write down what you missed.

Source for the introduction and topic grouping: [Gautam, About Me - Physical Design Interview Guide](https://physical-design-interview-guide.github.io/about/). Chipzo is not affiliated with the author.

## Related reading

- [Clock Tree Synthesis - Where Skew Budgets Actually Break](https://chipzovlsi.blogspot.com/2026/12/clock-tree-synthesis-where-skew-budgets.html)
- [IR Drop and Electromigration - The Power Problems That Show Up After Timing Closes](https://chipzovlsi.blogspot.com/2026/12/ir-drop-and-electromigration-power.html)
