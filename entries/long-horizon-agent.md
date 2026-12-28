---
layout: default
kind: glossary
title: "Long-Horizon Agent"
permalink: /entries/long-horizon-agent/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "An agent that works on one task for hours or days without a person stepping in. Small error rates multiply over many steps: 99 per cent a step gives about 37 per cent over a hundred steps."
published: true
---

A **long-horizon agent** is an agent that can work on one task for hours or days without a person stepping in. The *horizon* is the length of task it can carry through alone. Makers of models now use the phrase in their own product pages. Anthropic's list of models, read in December 2026, describes one of them as “For demanding reasoning and long-horizon agentic work”.

The difficulty is arithmetic. A task is a chain of steps, and one bad step can spoil the rest. IBM's forecast video for 2027 gives the sum. If each step is right 99 per cent of the time, a task of 100 steps succeeds about 37 per cent of the time. Raise each step to 99.9 per cent, and the same task succeeds about 90 per cent of the time. The figures are right, on the assumption that the steps fail independently and that nothing catches a failure: 0.99 multiplied by itself 100 times is 0.366. They explain why an agent that looks reliable in a five-minute demonstration can disappoint over an afternoon. The same sum applies to a chain of hand-offs between agents when nothing checks the work passed along, which is a reason to count the hand-offs before adding agents to a design.

Two things lengthen the horizon, in the video's account. Models make fewer mistakes, and many are now trained on long tasks so that they catch and repair their own. And the *[harness](/entries/harness/)* helps. It saves checkpoints, so that a failed task can resume from the last good point, and it compacts old context, so that the model's window does not fill (see *[Context Management](/entries/context-management/)* and *[Durable Workflow](/entries/durable-workflow/)*). The Dictionary would add a third: a check after each step turns a silent error into a caught one, which is the purpose of *[verification](/entries/verification/)*.

The video says that the length of task an agent can handle alone has been “doubling every few months”. A well-known measurement is that of the research group METR. In March 2025 it reported that the length of task leading models could complete had doubled about every seven months for six years. Two details of the measure matter. The length of a task is counted in the time a skilled person would need for it. And the headline figure is the length at which a model succeeds half the time. A task finished one time in two shows progress and leaves the checking still to be done.

The video ends the topic with a fair question: what would you do with an agent that can run by itself for a week? A second question belongs beside it: who will look at what it did? See *[Fully Autonomous Agent Myth](/entries/fully-autonomous-agent-myth/)*.

## See also

[Harness](/entries/harness/) · [Agentic Loop](/entries/agentic-loop/) · [Durable Workflow](/entries/durable-workflow/) · [Context Management](/entries/context-management/) · [Verification](/entries/verification/) · [Fully Autonomous Agent Myth](/entries/fully-autonomous-agent-myth/) · [Autonomous Scientific Discovery](/entries/autonomous-scientific-discovery/) · [AI-Native Architecture](/entries/ai-native-architecture/)

## Sources

- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. Quotations are from the video's captions. The arithmetic was checked: 0.99 to the power 100 is 0.366, and 0.999 to the power 100 is 0.905.
- METR, [“Measuring AI Ability to Complete Long Software Tasks”](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), March 19, 2025. METR's page says this set of measurements is no longer updated with new models. Its later figures were not read for this entry.
- Anthropic, [Models overview](https://platform.claude.com/docs/en/models/overview), read December 28, 2026.
