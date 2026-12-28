---
layout: default
kind: glossary
title: "AI-Native Architecture"
permalink: /entries/ai-native-architecture/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "Software built from the start around an AI model, with specialised agents, a layer that hands out their work, and a loop that governs them. The claim that this beats one agent with good tools has been asserted and has not been shown."
published: true
---

**AI-native architecture** is a way of building software in which an AI model sits at the centre from the first day and the rest of the program is arranged around it. The phrase is set against a common practice of recent years: taking software written long ago and adding a chat box to it.

IBM's forecast video for 2027 gives a full description. At the centre is a *[foundation model](/entries/foundation-model/)*, treated as a service that the whole system calls on. Around it work many specialised agents, each with a narrow job. The video calls these swarms, a word this Dictionary uses more narrowly (see *[Swarm](/entries/swarm/)*). An orchestration layer hands out the jobs and keeps the agents in touch with one another (see *[Agent Orchestration](/entries/agent-orchestration/)*). A continuous loop governs the whole while it runs. The result is what the video calls an *[intelligent workflow](/entries/intelligent-workflow/)*.

The description is useful. The claim attached to it needs care. The video calls the added chat box “obsolete” and offers no measurement, cost, or failure in support. The same video supplies an argument on the other side. In its account of the *[long-horizon agent](/entries/long-horizon-agent/)*, a task of a hundred steps succeeds about 37 per cent of the time when each step is right 99 per cent of the time. A hand-off between two agents is a step too. Where agents work in a chain, each depending on the one before and with nothing to catch a mistake, every hand-off multiplies in its own chance of error. An added agent can also raise reliability, when its job is to check or to repeat the work of another. Whether many agents do better than one agent with good tools depends on the design and the job, and it has to be measured.

Two terms are easily confused. *[Agentic native design](/entries/agentic-native-design/)* is about making a site or a document usable by the agents that visit it. AI-native architecture is about what a piece of software is built from. A system can have either without the other.

## See also

[Intelligent Workflow](/entries/intelligent-workflow/) · [Foundation Model](/entries/foundation-model/) · [Agent Orchestration](/entries/agent-orchestration/) · [Swarm](/entries/swarm/) · [Long-Horizon Agent](/entries/long-horizon-agent/) · [Agentic Native Design](/entries/agentic-native-design/) · [Harness](/entries/harness/)

## Sources

- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. Quotations are from the video's captions. The video is a set of predictions on a vendor's channel. It was read from its captions, which describe no working system; the pictures were not reviewed.
- The comment on hand-offs is the Dictionary's, applying the video's own arithmetic.
