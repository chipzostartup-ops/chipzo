---
title: Virtual Interfaces and uvm_config_db - How the Testbench Reaches the DUT
slug: uvm-config-db-virtual-interface
keyword: uvm config db virtual interface
hook: Classes are dynamic and interfaces are static. This is the bridge between them.
cta: Save this for your next interview.
tags: uvm, verification, testbench, interview
date: 2026-12-30
---

## Key takeaways

- A virtual interface is a handle to a real interface instance
- The top module puts the handle into `uvm_config_db`
- Components get it in their build phase
- Always check the result of `get`

## Set in the top module

```
uvm_config_db#(virtual bus_if)::set(null, "uvm_test_top.*", "vif", bif);
```

## Get in the driver

```
if (!uvm_config_db#(virtual bus_if)::get(this, "", "vif", vif))
  `uvm_fatal("NOVIF", "virtual interface not set")
```

## Usual reasons it fails

The type does not match exactly, the field name differs, or the path pattern does not cover the component. The `+UVM_CONFIG_DB_TRACE` plusarg shows every set and get.

## Example scenario

**This is an illustrative example, not a real person's story.**

A test dies at time zero with a null handle in the driver. The fresher finds that the set call used the name vif and the get call used v_if. The names must match exactly.

## Interview answer

"The driver is a class, so it cannot reference a module signal directly. It uses a virtual interface handle passed through the config database."

## Related reading

- [UVM Phases - The Order Everything Actually Runs In](https://chipzovlsi.blogspot.com/2026/12/uvm-phases-order-everything-actually.html)
- [UVM Sequence, Sequence Item, Sequencer and Driver - Who Talks to Whom](https://chipzovlsi.blogspot.com/2026/12/uvm-sequence-sequence-item-sequencer.html)
