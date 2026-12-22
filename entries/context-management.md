---
layout: default
kind: glossary
title: "Context Management"
permalink: /entries/context-management/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "The running work, during a task, of deciding what stays in a model's context window, what is summarised, what is stored outside it, and what is dropped."
published: true
---

**Context management** is the running work, during a task, of deciding what stays in a model's *[context window](/entries/context-window/)*, what is summarised, what is stored outside it to be fetched later, and what is dropped.

The need comes from a hard limit. The window is finite, and an agent at work fills it quickly: every file it reads, every command result, and every exchange with the user takes room. The trouble starts before the window is full. A model's use of what it has been given can get less reliable as the amount grows. The database company Chroma tested eighteen models in 2025 and named the effect *context rot*: “model performance degrades as input length increases, often in surprising and non-uniform ways.” An agent three hours into a job can lose hold of an instruction it was given in the first five minutes.

The common techniques are few:

- **Compaction.** When the window nears its limit, the conversation so far is summarised and the work continues from the summary.
- **Notes outside the window.** The agent writes decisions, progress, and open questions to a file, and reads them back when needed. This is the working end of *[agent memory](/entries/agent-memory/)*.
- **Loading on demand.** A short index stays in view, and the full document is opened only when the task calls for it.
- **Sub-agents.** A *[sub-agent](/entries/sub-agent/)* can do a piece of the reading in its own window and return a short report, which keeps most of that material out of the main conversation.

Each of these limits what is in view at a given moment, and two of them can lose detail. A summary keeps what seemed important when it was written, and the detail that matters two hours later may not be in it. A sub-agent's report is its judgement of what was worth passing on. Notes and indexed documents keep the full text, but only for an agent that knows where to look. So the rule that follows is a clerk's rule: anything that must survive is written to a file, on purpose, before the summary happens, and the file is listed where a later turn will find it.

Our own system works this way. Long conversations are summarised automatically. What has to last is kept in dated notes, with a one-line index that is always loaded and fuller notes that are opened on demand.

*[Context engineering](/entries/context-engineering/)* is the design of what a model is given and of the rules for handling it. Context management is the running of those rules once the task is under way. Speakers often use the two terms interchangeably, and in practice the work overlaps.

## See also

[Context Engineering](/entries/context-engineering/) · [Context Window](/entries/context-window/) · [Agent Memory](/entries/agent-memory/) · [Sub-agent](/entries/sub-agent/) · [Token Anxiety](/entries/token-anxiety/) · [Context Window Database Myth](/entries/context-window-database-myth/) · [Grep Architecture](/entries/grep-architecture/)

## Sources

- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026.
- Anthropic, [“Effective context engineering for AI agents”](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), September 29, 2025, which names compaction, structured note-taking, and sub-agent architectures. Loading on demand is added here from our own practice.
- Kelly Hong, Anton Troynikov, and Jeff Huber, [“Context Rot: How Increasing Input Tokens Impacts LLM Performance”](https://research.trychroma.com/context-rot), Chroma, July 14, 2025.
- The description of our own system is from our records.
