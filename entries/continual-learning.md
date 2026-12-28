---
layout: default
kind: glossary
title: "Continual Learning"
permalink: /entries/continual-learning/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "A model that goes on learning after it is deployed, with its weights updated from new experience. Most agents today keep notes and reread them, and the model underneath stays the same."
published: true
---

**Continual learning** is a model's going on learning after it has been put to use, so that new experience changes the model itself. In research the term covers systems that learn tasks one after another. In talk about agents it has a narrower meaning: the model's weights are updated from the work that its agents do.

Most agents in use today improve in a different way. A model is usually deployed with its weights fixed. An agent built on it gets better at a job by writing things down: facts and decisions in *[agent memory](/entries/agent-memory/)*, and repeatable methods in a *[skill](/entries/skill/)*. Next time it reads the notes. IBM's forecast video for 2027 describes the arrangement well. Agents save “notes about what worked” and reread them, and the model underneath “has remained unchanged”.

The video sketches how continual learning might work, in three stages. A trace records each step an agent took and each tool it called. The trace is graded: which steps worked, and whether the tests passed. The good runs then feed a small round of further training, which changes the weights. This is *[fine-tuning](/entries/fine-tuning/)* made part of the agent's ordinary round of work: done often, automatically, and on the agent's own record.

The presenter who proposes the idea calls it “a bit of a long shot”. He says that some tools already retrain their models on user feedback every few days, and that the large laboratories call continual learning a missing piece. He names no tool and no laboratory. The risk he does name is *[catastrophic forgetting](/entries/catastrophic-forgetting/)*: new training can spoil what a model already did well.

The Dictionary adds two cautions of its own. The grading is the weak joint. A model trained on its own graded work learns whatever the grader rewards, which is the problem described under *[Reward Hacking](/entries/reward-hacking/)*. And notes have a virtue that weights lack. An owner can open a note, correct it, or delete it. A change to a model's weights cannot be read in that way.

## See also

[Catastrophic Forgetting](/entries/catastrophic-forgetting/) · [Fine-tuning](/entries/fine-tuning/) · [Agent Memory](/entries/agent-memory/) · [Skill](/entries/skill/) · [Reward Hacking](/entries/reward-hacking/) · [Training Cutoff](/entries/training-cutoff/) · [Model](/entries/model/)

## Sources

- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026. Quotations are from the video's captions. The statements about tools that retrain every few days and about the laboratories are the presenter's and were not checked.
- James Kirkpatrick and others, [“Overcoming catastrophic forgetting in neural networks”](https://arxiv.org/abs/1612.00796), arXiv:1612.00796, for the research sense of learning tasks “in a sequential fashion”.
