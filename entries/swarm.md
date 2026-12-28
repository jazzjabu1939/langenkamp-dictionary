---
layout: default
kind: glossary
title: "Swarm"
permalink: /entries/swarm/
date: 2026-12-22
seeded: 2026-12-15
first_published: 2026-12-22
last_revised: 2026-12-28
summary: "Many sub-agents set to work on one job at the same time. It can buy speed with tokens and does nothing for an unclear goal."
published: true
---

A **swarm**, in current use, is many *[sub-agents](/entries/sub-agent/)* set to work on one job at the same time. A coding agent asked to swarm a task splits it into pieces, starts a separate agent on each, and gathers what they return.

The word has an older and stricter meaning. *Swarm intelligence*, a term introduced in robotics research in 1989, describes many simple units that produce organised behaviour with nobody in charge, as ants and bees do. Today's swarms usually have someone in charge: one agent holds the plan and hands out the work, which is *[agent orchestration](/entries/agent-orchestration/)* at a large scale. The name has kept the picture of the crowd and dropped the part about having no leader. The word is also a proper name. In October 2024 OpenAI published a sample framework called Swarm, built around handing a conversation from one agent to the next, which is a different thing from many agents working at once.

The streamer xQc gave the casual sense a memorable definition in December 2026, while building a game by voice: “When I say ‘swarm it,’ it means subagents out the wazoo.” Thibault Sottiaux of OpenAI replied with instructions for changing Codex's settings so that it could start up to 128 sub-agents in parallel, and followed them half a minute later with a warning: “Don't do this at home kids. This will destroy your usage.” Some products now use the word officially. Google's Antigravity added a `/swarm` command in November 2026.

That warning is the trade. Every sub-agent reads its own instructions and files and spends its own tokens (see *[Token Burn](/entries/token-burn/)*). On a job that divides cleanly a swarm can finish sooner, and it nearly always uses more tokens. When the pieces overlap, the time spent coordinating them can cancel the gain. Google's documentation says so in plain terms: “Every worker is its own agent, so a swarm uses quota much faster than a single conversation.” It suits work that divides into pieces which do not depend on one another: searching forty files, testing ten options, drawing twelve cars. It suits badly any work where each step depends on the last, or where several agents would change the same file.

More workers do not repair an unclear goal. An engineer who joined the stream reminded xQc to get the gameplay right before the graphics. His answer: “I forgot I'm making a game.”

The Dictionary uses *swarm* for a burst of parallel work on one job. A group of agents with lasting roles and shared memory is what it calls an *[agent collective](/entries/agent-collective/)*. Products do not all draw the line in the same place.

## See also

[Sub-agent](/entries/sub-agent/) · [Agent Orchestration](/entries/agent-orchestration/) · [Agent Collective](/entries/agent-collective/) · [Token Burn](/entries/token-burn/) · [Routing Logic](/entries/routing-logic/) · [AI-Native Architecture](/entries/ai-native-architecture/) · [Long-Horizon Agent](/entries/long-horizon-agent/)

## Sources

- Matthew Berman, [“What xQc Gets Right About AI”](https://youtu.be/I_DQY3v5Hfo), December 15, 2026, for the quotations from xQc. Engineers from the companies whose products he was using appear on the stream as guests.
- Thibault Sottiaux (@thsottiaux), [instructions](https://x.com/thsottiaux/status/2132327938427425201) and [warning](https://x.com/thsottiaux/status/2132328102026199477), posts on X, December 14, 2026 (UTC).
- Ilan Bigio, [“Orchestrating Agents: Routines and Handoffs”](https://developers.openai.com/cookbook/examples/orchestrating_agents), OpenAI Cookbook, October 10, 2024, which introduces the Swarm sample framework.
- Google, Antigravity documentation, [Swarm](https://antigravity.google/docs/swarm.md), read December 22, 2026. The feature is marked as a preview.
- Gerardo Beni and Jing Wang, “Swarm Intelligence in Cellular Robotic Systems”, presented at a NATO workshop in Tuscany in June 1989 and published in *Robots and Biological Systems: Towards a New Bionics?* (Springer, 1993). The attribution of the term to this paper is the common one; the paper itself was not read for this entry.
