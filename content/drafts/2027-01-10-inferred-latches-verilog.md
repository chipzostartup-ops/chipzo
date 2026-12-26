---
title: Inferred Latches - The Verilog Bug You Did Not Ask For
slug: inferred-latches-verilog
keyword: inferred latch verilog
hook: Forget one else and the tool builds memory where you wanted plain logic.
cta: Save this for your next interview.
tags: rtl, verilog, interview
date: 2027-01-10
---

## Key takeaways

- A latch is inferred when a signal keeps its old value in some branch of combinational code
- Missing else and missing case items are the usual causes
- Default assignments at the top of the block prevent it
- SystemVerilog `always_comb` helps tools warn you

## The bug

```
always @(*) begin
  if (en)
    y = d;
end
```

When `en` is 0, `y` must hold its value, so hardware needs storage.

## The fix

```
always_comb begin
  y = 1'b0;
  if (en)
    y = d;
end
```

Every path now assigns `y`.

## Why it hurts

Latches complicate timing analysis and scan testing, and they can pass glitches while transparent. If you do want one, say so with `always_latch`.

## Example scenario

**This is an illustrative example, not a real person's story.**

A decoder works in most tests but holds a stale value for one select code. The fresher finds a case statement without a default. One default assignment at the top removes the latch.

## Interview answer

"A latch is inferred when not all paths assign the output. I give defaults, complete the case statement and use `always_comb`."

## Related reading

- [RTL Design vs Verification — How to Pick the Right Side](https://chipzovlsi.blogspot.com/2026/11/rtl-design-vs-verification-how-to-pick.html)
- [Blocking vs Non-Blocking in Verilog - The Race You Create Yourself](https://chipzovlsi.blogspot.com/2026/12/blocking-vs-non-blocking-in-verilog.html)
