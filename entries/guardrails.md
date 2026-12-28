---
layout: default
kind: glossary
title: "Guardrails"
permalink: /entries/guardrails/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "The controls that keep an AI model or agent inside set bounds: checks on what goes in, what comes out, and what it may do. The word promises a barrier, and many guardrails are judgments that can be wrong."
published: true
---

**Guardrails** are the controls that keep an AI model or agent inside the bounds its owner has set. The word is borrowed from the road, where a guardrail is the barrier at the edge. IBM's forecast video for 2027 describes guardrails as what keeps a model “inside the boundaries it's supposed to stay in”, and counts them among the biggest trends in AI of the last few years.

In practice the word covers several kinds of check. Some examine what goes in: a request is screened before the main model works on it. Some examine what comes out: an answer is tested before it is accepted. Some examine actions: a tool call is checked before it runs and after. OpenAI's kit for building agents uses the word in these three senses, as input guardrails, output guardrails, and tool guardrails. Its documentation gives an example of the first: a fast, cheap model screens requests, so that a slow, expensive one is not spent on misuse.

Three neighbouring controls are different things. A *[sandbox](/entries/sandbox/)* limits what a running program can reach, whatever the program decides to do. *[Approval gating](/entries/approval-gating/)* stops and asks a person. An instruction in a *[system prompt](/entries/system-prompt/)* asks the model to behave and enforces nothing. A guardrail is a check that runs automatically and can block.

The metaphor claims more than the thing delivers. A steel rail stops a car without having to recognise it. Many guardrails are themselves models passing judgment on text, and a judgment can be wrong in both directions: it can let a harmful request through, and it can refuse a harmless one. A *[jailbreak](/entries/jailbreak/)* is an attempt to get past them. A *[prompt injection](/entries/prompt-injection/)* may arrive by a route that no guardrail watches. Placement matters too. The same documentation notes that when a guardrail runs alongside the main model, and not before it, the main model “may already have started before the guardrail completes”.

Four questions are worth asking about any product's guardrails. What exactly is checked? At what moment? By what? And what happens when the check fails?

## See also

[Sandbox](/entries/sandbox/) · [Approval Gating](/entries/approval-gating/) · [System Prompt](/entries/system-prompt/) · [Jailbreak](/entries/jailbreak/) · [Prompt Injection](/entries/prompt-injection/) · [Trust Layer](/entries/trust-layer/) · [Harness](/entries/harness/) · [AI Agent Identity and Certification](/entries/ai-agent-identity-and-certification/)

## Sources

- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. The quotation is from the video's captions.
- OpenAI, Agents SDK documentation, [Guardrails](https://openai.github.io/openai-agents-python/guardrails/), read December 28, 2026.
- The comparison with a steel rail and the four questions are the Dictionary's.
