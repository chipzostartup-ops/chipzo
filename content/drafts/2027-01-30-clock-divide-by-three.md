---
title: Divide by 3 Clock With 50 Percent Duty Cycle
slug: clock-divide-by-three
keyword: clock divide by three
hook: Divide by 2 is easy. Divide by 3 is what interviewers like to ask.
cta: Save this for your next interview.
tags: rtl, sta, interview
date: 2027-01-30
---

## Key takeaways

- A counter on one edge gives a high time of one or two cycles out of three
- A 50 percent duty cycle needs a high time of 1.5 input cycles
- Using the falling edge adds the missing half cycle
- The result is 50 percent only if the input clock is 50 percent

## The method

Count 0, 1, 2. Make a pulse that is high for one cycle. Copy it on the falling edge, so the copy is half a cycle late. OR the two together.

```
module div3 (input logic clk, rst_n, output logic clk_div3);
  logic [1:0] cnt;
  logic p, n;

  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n)        cnt <= 2'd0;
    else if (cnt == 2) cnt <= 2'd0;
    else               cnt <= cnt + 2'd1;

  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) p <= 1'b0;
    else        p <= (cnt == 2'd1);

  always_ff @(negedge clk or negedge rst_n)
    if (!rst_n) n <= 1'b0;
    else        n <= p;

  assign clk_div3 = p | n;
endmodule
```

The two pulses overlap for half a cycle, so the OR output does not dip in the middle.

## Things to mention

The path from p to n has only half a cycle for timing. The new clock must be declared with create_generated_clock. In an FPGA, prefer a PLL or a clock enable over logic-made clocks.

## Example scenario

**This is an illustrative example, not a real person's story.**

A candidate gives a counter answer with a high time of one cycle. Asked for equal high and low times, they add the falling edge copy and draw both waveforms to show 1.5 cycles each.

## Interview answer

"I build a one-cycle pulse from a mod 3 counter, delay a copy by half a cycle on the negative edge and OR them."

## Related reading

- [Setup Time vs Hold Time](https://chipzovlsi.blogspot.com/2026/11/setup-time-vs-hold-time-difference-that.html)
- [Clock Skew vs Clock Jitter](https://chipzovlsi.blogspot.com/2026/11/clock-skew-vs-clock-jitter-difference.html)
