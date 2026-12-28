---
layout: default
kind: glossary
title: "Intelligent Workflow"
permalink: /entries/intelligent-workflow/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "A sequence of work that software carries out itself, choosing each next step, where earlier software only helped a person through the steps. The useful question is what decides when a person is asked."
published: true
---

An **intelligent workflow** is a sequence of work that software carries out itself, choosing each next step, where earlier software only helped a person through the steps. IBM's forecast video for 2027 puts it in three words: the software no longer assists the workflow, “it runs it”. In the video the intelligent workflow is what an *[AI-native architecture](/entries/ai-native-architecture/)* produces.

The word *intelligent* marks one change. An ordinary automated workflow follows rules written in advance: if the invoice is over a set amount, send it to a manager. In the video's account the agents “dynamically follow different types of logic and learn”, in place of “hard coded rules”. A model reads the case and chooses the next step. That lets the workflow deal with cases nobody wrote a rule for. It also means that the path can differ from one run to the next, so the record of each run matters more than it did.

A workflow that runs itself still needs three things the phrase does not mention. It needs a list of the steps at which a person must be asked first, which is *[approval gating](/entries/approval-gating/)*, and a named person to ask, which is the point of *[human in the loop](/entries/human-in-the-loop/)*. It needs a check after each step, made against something outside the model that did the step (see *[Verification](/entries/verification/)*). And it needs to survive a failure halfway through without starting again or doing a step twice, which is the subject of *[Durable Workflow](/entries/durable-workflow/)*.

The account given here is from a vendor's forecast. The video does not claim to have coined the phrase, and this entry does not trace its history. The video's captions describe no working example and give no figures. A fair test of any product sold under the name is to ask three questions. Which steps does it take alone? Which does it refer to a person? How would anyone know that a step had gone wrong?

## See also

[AI-Native Architecture](/entries/ai-native-architecture/) · [Durable Workflow](/entries/durable-workflow/) · [Human in the Loop](/entries/human-in-the-loop/) · [Approval Gating](/entries/approval-gating/) · [Verification](/entries/verification/) · [Agentic Loop](/entries/agentic-loop/) · [Long-Horizon Agent](/entries/long-horizon-agent/)

## Sources

- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. Quotations are from the video's captions.
- The three requirements and the three questions are the Dictionary's.
