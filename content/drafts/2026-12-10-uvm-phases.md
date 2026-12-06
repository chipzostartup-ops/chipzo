---
title: UVM Phases - The Order Everything Actually Runs In
slug: uvm-phases
keyword: uvm phases
hook: A testbench that "randomly" fails to connect is usually a phase-order problem, not a coding problem.
cta: Save this. Phase order is the first thing an interviewer asks you to draw.
tags: uvm, systemverilog, verification, testbench, interview
date: 2026-12-10
---

## Key takeaways

- `build` runs top-down, so a parent creates and configures a child before the child exists
- `connect` runs bottom-up, so each child has finished its own wiring before its parent connects to it
- `run` is the only phase that consumes simulation time; the other eight are functions that finish in zero time
- `run` never ends by itself; it ends when every raised **objection** has been dropped
- `extract`, `check` and `report` run after time stops, which is why scoreboard checks belong there
- `run_phase` runs in parallel with the runtime sub-phases (`reset`, `configure`, `main`, `shutdown`)

## The nine standard phases

UVM calls the same fixed list of phases on every component. You do not control the order, and you cannot skip one.

1. `build` - create children, set configuration
2. `connect` - connect ports and analysis exports
3. `end_of_elaboration` - last changes after the hierarchy is frozen
4. `start_of_simulation` - banners, file handles, initial values
5. `run` - stimulus and checking, the only timed phase
6. `extract` - pull final state out of the DUT
7. `check` - scoreboard and coverage checks
8. `report` - print the summary
9. `final` - close files and release resources

Memorise this list as build, connect, end_of_elaboration, start_of_simulation, run, extract, check, report, final. It is asked in almost every UVM interview.

## Functions and tasks

Eight of the nine phases are declared as `function`. They execute in zero simulation time, so you cannot put a delay or an `@(posedge clk)` inside them.

Only `run_phase` is a `task`. That is a deliberate design choice: everything that needs time belongs in one place, and everything that only arranges the testbench stays fast and deterministic.

```systemverilog
function void build_phase(uvm_phase phase);
  super.build_phase(phase);
  drv = driver::type_id::create("drv", this);
endfunction

task run_phase(uvm_phase phase);
  phase.raise_objection(this);
  repeat (20) begin
    @(posedge vif.clk);
    drive_one();
  end
  phase.drop_objection(this);
endtask
```

If you call `super.build_phase(phase)` and then create children, the parent exists before the child. That is what top-down traversal guarantees.

## Why build and connect go in opposite directions

`build` goes top-down because a child cannot be configured before it is created, and the component that knows the configuration is usually the parent. The test sets a virtual interface or a config object in its own `build_phase`, and the driver picks it up later in the same phase because the test is above the driver.

`connect` goes bottom-up so that each child has finished wiring its own ports and exports before its parent connects to them. Every component already exists once `build` is over, so this is about which connections are complete, not about which objects exist. If `connect` ran top-down, a parent could connect to a child whose own wiring was not finished yet.

This is the single most useful sentence to remember: **build creates, connect wires**. Almost every "my driver has a null virtual interface" bug is a component created in the wrong phase or a `uvm_config_db::set` issued after the `get`.

## Objections decide when run ends

The `run` phase starts when every component has entered it and finishes when the last objection is dropped. If nobody raises an objection, `run` ends in the same time step and the simulation stops before any stimulus appears.

```systemverilog
phase.raise_objection(this, "sending 20 packets");
// ... drive stimulus ...
phase.drop_objection(this, "done");
```

Raise the objection in the component that generates stimulus, usually the sequence or the test, not in the driver. A driver that raises and drops around every single transaction works, but it makes the end of the test depend on driver scheduling rather than on the sequence finishing.

A timeout is the usual symptom of a missing drop. If the log stops with no error and the simulator sits at the same time, check for an objection that was raised and never released.

## After run: extract, check, report, final

Once the objections reach zero, time stops and the remaining phases run in zero time. `extract` is for reading final counters, `check` is for comparing them against expectations, and `report` prints whatever the test needs in the summary.

This ordering matters. A scoreboard comparison placed in `run_phase` can run while the DUT is still draining. A comparison in `check_phase` runs after the last transaction has been observed, which is the only safe place for a final count.

`final` is for cleanup only. Nothing you do there can change pass or fail, because the verdict has already been computed.

## Runtime sub-phases and jumping

Modern UVM also has a runtime domain with `pre_reset`, `reset`, `configure`, `main`, `shutdown` and `pre_shutdown`. These run in parallel with the plain `run_phase`, which is why a test that uses both can look like it is doing two things at once. Pick one style per testbench and stay with it.

`uvm_phase::jump()` can move the phase controller back to an earlier runtime phase, for example to re-run `configure` after a reset. It is powerful and easy to misuse. Do not use it to paper over a missing reset sequence.

## How to answer in an interview

Say this:

"UVM has nine standard phases: build, connect, end_of_elaboration, start_of_simulation, run, extract, check, report and final. Build is top-down so parents can create and configure children. Connect is bottom-up so each child is wired before its parent connects to it. Only run is a task and consumes time. Run ends when all objections are dropped, so a missing drop shows up as a hang or timeout. Final checks belong in check_phase, after time has stopped."

If they ask for the order, write it out. If they ask why connect is bottom-up, the answer is "because each child finishes its own connections before its parent connects to it".

## What to do next

Open your testbench and add a `uvm_info` with the phase name at the start of `build_phase`, `connect_phase`, `end_of_elaboration_phase` and `start_of_simulation_phase`. Run one short test and read the order in the log. Then delete one `drop_objection` and watch what the timeout tells you. Both exercises take ten minutes and make the phase list stick.
