---
title: Constrained Random Verification - Why Random Tests Find Bugs Directed Tests Never Will
slug: constrained-random-verification
keyword: constrained random verification
hook: Directed tests prove the cases you thought of. Random tests find the ones you did not.
cta: Save this for the verification round of your interview.
tags: verification, systemverilog, randomisation, coverage, interview
date: 2026-12-22
---

## Key takeaways

- Directed tests check specific scenarios written by hand and cover only what the author imagined
- Constrained random tests generate many legal stimulus combinations automatically
- Constraints keep the randomness legal so the design does not receive impossible inputs
- Coverage tells you which scenarios the random tests actually reached
- A scoreboard and checkers decide pass or fail without human inspection
- The loop is: randomise, run, measure coverage, then steer the constraints

## Why directed tests run out

A directed test lists the exact inputs and the exact expected outputs. It is easy to write and easy to
debug, but the number of interesting cases in a modern design is far larger than anyone can enumerate.

The bugs that survive are usually at the edge of the list: unusual ordering, back-to-back events, or a
rare combination of modes.

## What the constraints do

Fully random stimulus would mostly be illegal. A bus protocol might forbid a certain combination of
control bits, and a packet might need a valid length field.

In SystemVerilog you declare fields with the rand keyword and describe legal relationships in a
constraint block. The solver picks values that satisfy all constraints at once, so every generated
transaction is valid but different.

Constraints can also bias the distribution, for example making short packets common and long ones rare,
which shapes where the test spends its time.

## Checking without a human

Random tests produce too many results to read. A **scoreboard** holds a reference model or expected
result for each transaction and compares it with what the design produces. **Assertions** check
protocol rules continuously. A failure is reported automatically and the seed that caused it is
recorded, so the failing test can be replayed.

## Closing the loop with coverage

Randomness does not guarantee that the interesting cases were hit. **Functional coverage** defines the
scenarios that matter and reports which ones were reached.

If a case stays uncovered after many seeds, tighten the constraints toward it or add a directed
sequence. When coverage reaches the goal and the checks pass, you have evidence of verification rather
than just a lack of failures.

## How to answer in an interview

Say this:

"Constrained random verification generates many legal stimuli using rand variables and constraint
blocks. A scoreboard and assertions check results automatically, and functional coverage measures what
was exercised. I steer constraints based on coverage holes and replay failures using the stored seed."

## What to do next

Write a small class with two rand fields and a constraint that links them. Generate a hundred values and
check that none of them break the rule.
