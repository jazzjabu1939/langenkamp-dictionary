---
layout: default
kind: glossary
title: "Catastrophic Forgetting"
permalink: /entries/catastrophic-forgetting/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "The loss of an ability a neural network already had, caused by training it on something new. It is the standing risk of fine-tuning and of any model that keeps learning after it is deployed."
published: true
---

**Catastrophic forgetting** is what happens when a neural network is trained on something new and loses an ability it already had. The new training adjusts weights that held the old knowledge, and the old knowledge is overwritten.

The term is an old one in research on neural networks. A paper by James Kirkpatrick and thirteen colleagues, posted in 2016, observed that it “has been widely thought that catastrophic forgetting is an inevitable feature of connectionist models”. The paper proposed a remedy: slow down the learning on the weights that matter most to the old tasks. The authors showed the method on a set of handwritten-digit tasks and on several Atari games learned one after another.

The problem has not gone away. IBM's forecast video for 2027 names it as “the big risk” of *[continual learning](/entries/continual-learning/)*, and as the same problem that *[fine-tuning](/entries/fine-tuning/)* has: new learning “overwrites what the model already knew quite well”, and the model can end up worse.

The practical lesson is for anyone who tunes a model. A model tuned to do one job better should be tested again on the jobs it did before. A training report shows progress on the new task and says nothing about the old ones.

The same risk is one reason agents are given notes in place of new weights. A fact added to *[agent memory](/entries/agent-memory/)* or a method written into a *[skill](/entries/skill/)* takes nothing away from the model underneath.

## See also

[Continual Learning](/entries/continual-learning/) · [Fine-tuning](/entries/fine-tuning/) · [Agent Memory](/entries/agent-memory/) · [Skill](/entries/skill/) · [Parameters](/entries/parameters/) · [Benchmark](/entries/benchmark/)

## Sources

- James Kirkpatrick and others, [“Overcoming catastrophic forgetting in neural networks”](https://arxiv.org/abs/1612.00796), arXiv:1612.00796. The abstract was read for this entry; the paper's account of earlier work on the problem was not, so no first use of the term is given here.
- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. Quotations are from the video's captions.
- The advice to retest old abilities after tuning is the Dictionary's.
