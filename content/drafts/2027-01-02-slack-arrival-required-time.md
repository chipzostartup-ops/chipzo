---
title: Slack in STA - How Arrival Time and Required Time Decide Pass or Fail
slug: slack-arrival-required-time
keyword: slack in static timing analysis
hook: Every line of a timing report ends in one number. Here is where it comes from.
cta: Save this for your next interview.
tags: sta, timing, setup, hold, interview
date: 2027-01-02
---

## Key takeaways

- Arrival time is when data actually reaches the endpoint
- Required time is when it must arrive, or must not arrive before
- Setup slack is required minus arrival
- Hold slack is arrival minus required
- Negative slack means a violation

## Setup example

Clock period is 10 ns. Launch clock-to-Q is 1 ns, logic delay is 6 ns, and capture setup time is 0.5 ns. Assume no skew.

Arrival time is 1 + 6 = 7 ns. Required time is 10 - 0.5 = 9.5 ns. Slack is 9.5 - 7 = 2.5 ns, so the path passes.

## Hold example

Hold is checked at the same clock edge. With clock-to-Q of 0.2 ns, logic delay of 0.1 ns and hold time of 0.4 ns, arrival is 0.3 ns and required is 0.4 ns. Slack is -0.1 ns, a hold violation.

## What moves slack

Capture clock arriving later than launch clock helps setup and hurts hold. Clock uncertainty reduces both. Clock period changes setup slack but not normal hold slack.

## Example scenario

**This is an illustrative example, not a real person's story.**

A fresher sees -0.2 ns setup slack and starts editing RTL at random. A better first step is to read the report line by line and find where the arrival time grows. If one cell on a long net dominates, buffering or placement may be enough.

## Interview answer

"For setup I subtract arrival from required, and for hold I subtract required from arrival. Positive means met. Frequency fixes setup but does not fix hold."

## Related reading

- [Hold Time Violations - Why Frequency Cannot Save You and How to Actually Fix Them](https://chipzovlsi.blogspot.com/2026/12/hold-time-violations-why-frequency.html)
- [SDC Constraints - The Five Commands That Tell the Tools What Your Chip Must Do](https://chipzovlsi.blogspot.com/2026/12/sdc-constraints-five-commands-that-tell.html)
