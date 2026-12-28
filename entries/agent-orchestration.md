---
layout: default
kind: glossary
title: "Agent Orchestration"
permalink: /entries/agent-orchestration/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-28
summary: "The coordination of several agents, tools, and steps toward one larger task: dividing the work, ordering it, passing results along, and checking the whole."
published: true
---

**Agent orchestration** is the coordination of several agents, tools, and steps toward one larger task. Someone has to divide the work, decide what must happen before what, pass each result to whoever needs it next, and check the assembled whole. That someone is called the *orchestrator*. It may be a person, a fixed program, or another agent.

The usual arrangement has one lead agent that holds the plan and gives bounded pieces to *[sub-agents](/entries/sub-agent/)*: one reads the library's documentation, one writes the tests, one reviews the change. The lead agent collects their reports and decides what to do next. Anthropic's engineers describe the pattern as one in which a central model “dynamically breaks down tasks, delegates them to worker LLMs, and synthesizes their results.” The IBM video that prompted this entry describes the same shift for people. The developer moves “from implementing to conducting”, and the work becomes setting goals, breaking them into milestones, and judging what comes back.

Orchestration has costs. Every agent added spends its own tokens and brings one more report that somebody must read. Anthropic reported in 2025 that its multi-agent systems used “about 15× more tokens than chats.” The comparison is with ordinary chats; the same report puts a single agent at about four times a chat. Two agents editing the same file can overwrite each other's work. The usual remedies are to give the file one owner, to have the agents take turns, or to give each its own copy and review the merge. A sub-agent given too little background solves the wrong problem with great confidence. The sound default is one agent, with others added when the work plainly divides. The same engineers advise “finding the simplest solution possible, and only increasing complexity when needed.”

A management student already knows this job. It is what a general contractor does on a building site, or a project manager across departments. The questions carry over unchanged. Who holds the plan? Who may change what? How does work pass from one hand to the next without losing what was learned? Who checks the result, and against what?

Orchestration can itself be reassigned. In December 2026 the streamer xQc, moving a game project from one model to another, told the first: “Now I want her to become the orchestrator, right? So you pretty much have to fire yourself and give your job to her.”

## See also

[Sub-agent](/entries/sub-agent/) · [Swarm](/entries/swarm/) · [Agent Collective](/entries/agent-collective/) · [Routing Logic](/entries/routing-logic/) · [Work Handoff / Open Engine](/entries/work-handoff-open-engine/) · [We Can Be Friends!](/entries/we-can-be-friends/) · [Verification](/entries/verification/) · [AI-Native Architecture](/entries/ai-native-architecture/) · [Intelligent Workflow](/entries/intelligent-workflow/)

## Sources

- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026.
- Anthropic, [“Building effective agents”](https://www.anthropic.com/engineering/building-effective-agents), December 19, 2024, for the orchestrator-workers pattern and the advice on simplicity.
- Anthropic, [“How we built our multi-agent research system”](https://www.anthropic.com/engineering/multi-agent-research-system), June 13, 2025, for the token figure.
- Matthew Berman, [“What xQc Gets Right About AI”](https://youtu.be/I_DQY3v5Hfo), December 15, 2026, for the quotation from xQc.
