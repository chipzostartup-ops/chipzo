---
title: Round Robin Arbiter - Sharing One Resource Fairly
slug: round-robin-arbiter
keyword: round robin arbiter
hook: Fixed priority is simple, until one requester never gets a turn.
cta: Save this for your next interview.
tags: rtl, verification, interview
date: 2027-01-28
---

## Key takeaways

- An arbiter picks one requester when several ask at once
- Fixed priority is small but can starve low priority requesters
- Round robin moves the priority after each grant

## Fixed priority

Request 0 always wins over request 1, and so on. If request 0 stays high, the others wait forever.

## Round robin

After a requester is granted, it drops to lowest priority and the next one gets highest priority.

```
module rr_arbiter (
  input  logic       clk, rst_n,
  input  logic [3:0] req,
  output logic [3:0] gnt
);
  logic [3:0] base;                 // one-hot: highest priority
  logic [7:0] dreq, dgnt;

  assign dreq = {req, req};
  assign dgnt = dreq & ~(dreq - {4'b0, base});
  assign gnt  = dgnt[3:0] | dgnt[7:4];

  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n)    base <= 4'b0001;
    else if (|gnt) base <= {gnt[2:0], gnt[3]};
endmodule
```

The request vector is written twice so that the search can wrap around. The subtraction finds the first request at or above the base bit.

This version moves the priority every clock in which a grant is given. If a transfer takes several cycles, update the base only when the transfer ends.

## What to verify

At most one grant bit is high, a grant is given only to a requester, and a held request is served within four grants.

## Example scenario

**This is an illustrative example, not a real person's story.**

A bus has two masters under fixed priority, and the second one times out when the first is busy. Changing to round robin lets the two take turns.

## Interview answer

"Round robin gives fairness by rotating priority after each grant. I would assert that the grant is one-hot or zero and that no request starves."

## Related reading

- [SystemVerilog Assertions](https://chipzovlsi.blogspot.com/2026/12/systemverilog-assertions-immediate-vs.html)
- [RTL Design vs Verification](https://chipzovlsi.blogspot.com/2026/11/rtl-design-vs-verification-how-to-pick.html)
