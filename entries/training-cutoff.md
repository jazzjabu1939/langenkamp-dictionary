---
layout: default
kind: glossary
title: "Training Cutoff"
permalink: /entries/training-cutoff/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "The date after which a model's training data stops. The model knows nothing later unless it is told or looks it up, and it can be confidently out of date."
published: true
---

A **training cutoff** is the date after which a model's training data stops. Nothing that happened later is in the model. It can learn of later events only by being told in the conversation or by looking them up with a tool.

Makers publish the date for each model, and some publish two. Anthropic's list of models gives a “training data cutoff” and a “reliable knowledge cutoff”. It defines the second as the date “through which the model's knowledge is most extensive and reliable”, and describes the first as the broader range of data used.

The trouble a cutoff causes is quiet. Nothing marks, for the model, the place where its knowledge ends. Asked about software that has changed since, it can describe the old version with full confidence, which is one source of *[hallucination](/entries/hallucination/)*. Igor Kudryk's video of December 2026 gives the programmer's case. A programming language has had several releases since the model's cutoff. The model writes for the language it remembers. When the code fails, the model goes searching through web documentation that was laid out for human readers.

Two remedies follow. The first is for whoever makes a tool: let the tool describe itself. The video's example is Blood, a new programming language whose reference guide is installed with the language, so that the command `blood guide` prints it. The project's notes say that these guides “work offline”. An agent can ask the installed version what it does, and the answer comes from the documentation shipped with that version. This is a help and no guarantee, since a release can ship documentation that has not caught up with its code. Blood is, in its makers' words, “early pre-alpha”, and this entry takes from it only that one idea.

The second remedy is for whoever runs an agent: have it check the present state before it acts. Read the help text of the installed version. Look at the file as it is now. Write what has changed into *[AGENTS.md](/entries/agents-md/)* or a *[skill](/entries/skill/)*, where the agent will read it. *[Data Freshness](/entries/data-freshness/)* asks the same question of everything else an agent reads.

## See also

[Data Freshness](/entries/data-freshness/) · [Hallucination](/entries/hallucination/) · [AGENTS.md](/entries/agents-md/) · [Skill](/entries/skill/) · [RAG](/entries/rag/) · [Foundation Model](/entries/foundation-model/) · [Continual Learning](/entries/continual-learning/) · [Agentic Native Design](/entries/agentic-native-design/)

## Sources

- Igor Kudryk, [“AI Agents Just Got a New Programming Language (Blood is INSANE)”](https://youtu.be/7K14OLdGvu8), December 27, 2026, read from the video's automatic captions. The video names one model's cutoff from memory; no model's date is repeated here.
- Anthropic, [Models overview](https://platform.claude.com/docs/en/models/overview), read December 28, 2026, for the two kinds of cutoff.
- The Blood repository (anomalyco/blood): [README](https://github.com/anomalyco/blood/blob/dev/README.md) and [guide notes](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), read December 28, 2026. The language was not installed or tested for this entry.
- The second remedy is the Dictionary's.
