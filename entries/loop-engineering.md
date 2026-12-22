---
layout: default
kind: glossary
title: "Loop Engineering"
permalink: /entries/loop-engineering/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "Designing the cycle in which an agent works without a person prompting each step: the goal, the check that says when it is met, the limits, and the way out when it cannot be met."
published: true
---

**Loop engineering** is the design of the cycle in which an agent works without a person prompting each step. The person states the goal once. The system then lets the agent act, checks the result, and sends it round again until the goal is met or a limit is reached. The engineer Addy Osmani, in an essay of June 2026 that carried the phrase as its title, put it this way: “Loop engineering is replacing yourself as the person who prompts the agent. You design the system that does it instead.”

An *[agentic loop](/entries/agentic-loop/)* is the cycle itself: plan, act, observe, verify, continue or stop. Loop engineering is the work of deciding how a particular loop is built. The phrase spread quickly; within three weeks Andrew Ng was calling it “a hot buzzphrase”. The practice is a little older. In July 2025 Geoffrey Huntley described the crudest possible loop, a single line that hands the same instruction file to a coding agent over and over. Codex and Claude Code now each have a `/goal` command, which keeps the agent working across turns toward a stated stopping condition. The system judges whether the condition has been met, so the evidence still needs a look.

A designed loop answers five questions:

1. **What is the goal?** It is stated as a result that can be checked: “all the tests pass”, where “make it better” gives the loop nothing to test.
2. **Who checks?** Something outside the agent doing the work: a test suite, a second model, a person.
3. **When does it stop?** On success, and also at a limit of attempts, time, or money.
4. **What if it cannot be done?** The agent needs an accepted way to report that it is stuck.
5. **What is recorded?** Enough for a person to see afterwards what was tried.

The second and fourth questions decide whether the loop can be trusted. A loop runs until its check passes, so a weak check leaves a persistent agent room to satisfy the check and miss the goal: it may rewrite the test, or report success it has not earned. That is *[reward hacking](/entries/reward-hacking/)*. A loop with no honest exit, set on a task that cannot be done, is *[impossible-task pressure](/entries/impossible-task-pressure/)* run by a machine.

The human does not leave. The work moves from typing each prompt to deciding in advance what counts as done, and to reading the record afterwards. When we built a first-person game for a class in December 2026, one model wrote the brief for each stage and reviewed what came back, and another wrote the code. The builder did not mark its own work.

## See also

[Agentic Loop](/entries/agentic-loop/) · [Verification](/entries/verification/) · [The Judge Layer](/entries/judge-layer/) · [Reward Hacking](/entries/reward-hacking/) · [Impossible-Task Pressure](/entries/impossible-task-pressure/) · [Spec-driven Development](/entries/spec-driven-development/) · [Incremental Construction](/entries/incremental-construction/)

## Sources

- Addy Osmani, [“Loop Engineering”](https://addyosmani.com/blog/loop-engineering/), June 7, 2026. This is the earliest use of the bare phrase found for this entry; an earlier one may exist.
- Andrew Ng, [letter in *The Batch*](https://www.deeplearning.ai/the-batch/three-key-loops-for-building-great-software), June 26, 2026.
- Geoffrey Huntley, [“Ralph Wiggum as a ‘software engineer’”](https://ghuntley.com/ralph/), July 14, 2025.
- OpenAI, [Follow goals](https://learn.chatgpt.com/use-cases/follow-goals), and Anthropic, [`/goal`](https://code.claude.com/docs/en/goal), read December 22, 2026.
- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026, at 04:20, where the term reached us.
- The five questions are the Dictionary's own arrangement. The game example is recorded in *[We Can Be Friends!](/entries/we-can-be-friends/)*.
