---
title: Floorplanning - Aspect Ratio, Pin Placement and the Decisions You Cannot Undo
slug: floorplanning-basics
keyword: floorplanning in vlsi
hook: By the time placement starts, most of your area and timing fate is already sealed.
cta: Save this before your first floorplan review.
tags: physical-design, floorplanning, vlsi, asic, interview
date: 2026-12-17
---

## Key takeaways

- The floorplan fixes die size, IO ring, macro positions and the power grid before a single standard cell is placed
- A near-square die keeps average wirelength low; long thin dies trade wirelength for IO convenience
- Core utilization above roughly 80 percent leaves placement no room to relieve congestion
- Macro orientation and halo decide whether the router ever gets a clean channel between blocks
- Pin assignment is a timing and package decision, not a drawing exercise
- Revising the floorplan after CTS means redoing placement, clock tree and routing, so the cheap fixes are the early ones

## What the floorplan actually decides

Floorplanning is the stage where the die becomes a place instead of a number. You choose the die boundary,
the IO ring, where the hard macros sit, how the power grid is drawn, and where the core area begins.

Every later stage works inside those choices. Placement cannot move a macro. CTS cannot invent a channel
that the floorplan did not leave. The router cannot widen a pin that the package team already fixed.
This is why physical design engineers call the floorplan the highest-leverage hour of the project.

A useful mental model: placement and routing are optimisation problems, and the floorplan sets the
constraints of those problems. A bad objective can sometimes be optimised around. Bad constraints cannot.

## Die area and aspect ratio

**Aspect ratio** is height divided by width. A value of 1.0 is square. Most blocks land between 0.8 and 1.2,
and anything past roughly 1:2 starts to hurt.

Wirelength grows as the die gets skinnier, because cells that belong together end up far apart along the
long axis. A square shape minimises the average distance between random logic, which is why it is the
default when nothing else pushes you.

Pushing the ratio is sometimes correct. An edge block on a chip may need to match a neighbouring block's
height. An IO-heavy design may be perimeter-limited, so it grows until the pad ring fits. A memory
controller may want a short, wide shape to keep its bus straight.

Die area is also a cost contract. The foundry prices the reticle field and the wafer by area, so the number
you pick here is the number finance sees. Shrinking area to look efficient is a classic mistake: you pay
for it in congestion and in weeks of unclosable timing.

## Core utilization

**Core utilization** is the fraction of core area covered by cells. Standard practice is around 60 to 70
percent for a congested design and up to about 85 percent only when the team has effort to spare.

Utilization is not a target to maximise. It is a budget you spend on routing resources and on timing
optimisation room. The area you leave empty is the area the tool uses to fix problems later.

Also check that the core height is an integer multiple of the standard cell row height plus margins.
If the last row is a partial row, you have thrown away silicon and confused the placer at the same time.

## Macro placement

Hard macros are memories, analog blocks, PLLs and custom IP. They are fixed once placed, so their
position and orientation deserve more thought than the cells around them.

Place macros near the logic that talks to them, and turn them so their pin side faces that logic. A memory
rotated so its pins face a wall of neighbouring macros creates a routing detour that no optimiser fixes.

Leave a **halo** or keep-out margin around each macro. The halo is not wasted area; it keeps standard cells
away from the macro edge so the router has room to reach the macro pins. Designs that skip halos look dense and
route badly.

Avoid long, narrow channels between macros. A channel narrower than a few routing tracks becomes a
congestion trap, and the router will happily fail there rather than widen it.

## Pin placement

IO pins are limited resources on the die boundary, and the order you assign them is nearly permanent.
The package substrate, the bond diagram and the board layout all inherit your decision.

Assign pins by timing first. A critical signal should not enter at the far corner from its receiver.
Group related buses so they can be routed as a bundle, and keep differential pairs adjacent with matched
length and consistent layer changes.

Then check pin density against the pad pitch and the metal layer you plan to escape on. Pins packed
tighter than the escape routing can support become an automatic DRC failure at the end of the project,
when fixing them is most expensive.

## The power grid comes first

Draw the first version of the power grid during floorplanning, not after placement. Ring, stripes and
rails need to be planned around the macros, because a macro blocks the stripe that would have crossed it.

A grid that is too thin fails IR drop and electromigration later. A grid that is too thick eats routing
resources and can itself cause congestion. Both failures are discovered late, which is exactly the
problem.

## What you cannot undo

Some decisions are recoverable at a cost, and some are effectively permanent:

- **Die size and pad ring**: affects cost, package and the seal ring, so changing it restarts the flow
- **Macro positions and orientation**: the netlist and the clock tree grow around them
- **Pin order**: the package and board teams have already built on it
- **Power grid topology**: the mesh is woven through everything placed after it

The test is simple. Ask what has to be redone if this number changes. If the answer is placement, CTS
and routing, you are looking at an undo you cannot afford.

## How to answer in an interview

Say this:

"Floorplanning fixes die size, aspect ratio, macro placement, pin assignment and the power grid. I keep
the die near square unless the IO ring or a neighbour block forces otherwise, and I keep core utilization
around 70 percent so placement has room. I place macros near their logic with the pins facing it, and I
leave halos for routing. Pins I assign by timing and by package constraints, because that order is hard
to change later. Everything after this stage inherits these choices."

Then add the consequence: a floorplan mistake is not a bug you fix, it is a schedule you lose.

## What to do next

Take any block you know and sketch three floorplans: square, 1:2, and one with macros in the wrong
orientation. Estimate the wirelength difference by counting how far the biggest buses travel. That
exercise teaches more than a tool tutorial, because it shows why the constraint matters before the
tool complains.
