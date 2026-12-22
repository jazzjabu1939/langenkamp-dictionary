---
layout: default
kind: glossary
title: "Agentic Loop"
permalink: /entries/agentic-loop/
date: 2026-08-30
summary: "The repeating cycle in which an agent plans a next step, acts through a tool, observes the result, verifies what happened, and decides whether to continue, correct, escalate, or stop."
published: true
---

An **agentic loop** is the repeating cycle in which an agent plans a next step, acts through a tool, observes the result, verifies what happened, and decides whether to continue, correct, escalate, or stop.

The loop is what separates an agent from a chatbot. A chatbot produces an answer. An agent can let one result become evidence for the next action:

**plan → act → observe → verify → continue, correct, escalate, or stop**

Repetition alone does not make the loop dependable. Without verification, a mistaken observation becomes the premise for the next action. Without stopping conditions, persistence becomes wandering. Without escalation, the agent may keep attempting work after it has reached the edge of its authority or competence.

The harness gives the loop its practical shape: which tools the agent may use, what results it can observe, what counts as success, how much time or money it may spend, when approval is required, and how failure becomes visible. The model supplies the next-step judgment; the harness supplies the road, the guardrails, and the exits.

## Source

Seeded by IBM Technology's August 2026 video **“AI Model vs Agentic Harness: What Actually Drives AI,”** which separates the underlying model from the tools, memory, and operating loop surrounding it.

- IBM Technology / YouTube, “AI Model vs Agentic Harness: What Actually Drives AI”: <https://www.youtube.com/watch?v=ZELPNFXJ4_o>.

## See also

[Agent](agent.md) · [Harness](harness.md) · [Loop Engineering](/entries/loop-engineering/) · [Verification](verification.md) · [Covert Channel](covert-channel.md) · [The Judge Layer](judge-layer.md) · [Fully Autonomous Agent Myth](fully-autonomous-agent-myth.md) · [Incremental Construction](incremental-construction.md)
