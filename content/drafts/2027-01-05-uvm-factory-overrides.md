---
title: The UVM Factory - Swap a Component Without Editing the Testbench
slug: uvm-factory-overrides
keyword: uvm factory override
hook: The factory is why one testbench can serve hundreds of tests.
cta: Save this for your next interview.
tags: uvm, verification, testbench, interview
date: 2027-01-05
---

## Key takeaways

- Objects are registered with the factory using utility macros
- They are created with `type_id::create`, not `new`
- A test can override one type with a derived type
- Overrides must be set before the object is created

## Register and create

```
class my_driver extends uvm_driver #(my_item);
  `uvm_component_utils(my_driver)
  // constructor omitted
endclass

drv = my_driver::type_id::create("drv", this);
```

## Override from a test

```
my_driver::type_id::set_type_override(err_driver::get_type());
```

Put this in the build phase before the environment creates the driver. An instance override changes only one path.

## A common mistake

Calling `new` directly. The factory is bypassed and the override silently does nothing. Use `factory.print()` to see what is registered and overridden.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher writes an error injecting driver and overrides the normal one, but no errors appear. The environment created the driver with new, so the factory never saw it.

## Interview answer

"The factory lets a test replace a type with a subclass without touching the environment, as long as objects are built with type_id::create."

## Related reading

- [UVM Sequence, Sequence Item, Sequencer and Driver - Who Talks to Whom](https://chipzovlsi.blogspot.com/2026/12/uvm-sequence-sequence-item-sequencer.html)
- [Constrained Random Verification - Why Random Tests Find Bugs Directed Tests Never Will](https://chipzovlsi.blogspot.com/2026/12/constrained-random-verification-why.html)
