---
layout: default
kind: glossary
title: "Foundation Model"
permalink: /entries/foundation-model/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "A large AI model trained on broad data and then adapted to many different uses. Stanford researchers introduced the name in 2021 to mark such models as central and incomplete."
published: true
---

A **foundation model** is a large AI model trained once on a very broad body of data and then put to many different uses. The models behind today's chat assistants and agents are foundation models. One trained system writes, translates, summarises, and produces computer code, and can be adapted further for a particular job.

The name comes from a report by a large group of researchers at Stanford, posted in August 2021 and issued by the university's Center for Research on Foundation Models. It described a shift in the field toward models “trained on broad data at scale” and “adaptable to a wide range of downstream tasks”, and gave BERT, DALL-E, and GPT-3 as examples. The authors wrote that they chose the name “to underscore their critically central yet incomplete character”. A foundation is what other things are built on. It is also not yet the building.

The report's warning is still the reason the term is worth knowing. Because so many products are adapted from so few models, “the defects of the foundation model are inherited by all the adapted models downstream”. An error, a bias, or a gap in what one model knows (see *[Training Cutoff](/entries/training-cutoff/)*) can turn up in anything built on it, unless the adaptation or a later check catches it.

Some related words. *[Model](/entries/model/)* is the general term. The large language models are foundation models for text, and the term also covers models for images and other kinds of data. *[Fine-tuning](/entries/fine-tuning/)* is one way of adapting a foundation model to a job. *Frontier model* is a looser phrase of the industry's for the most capable models of the moment. IBM's forecast video for 2027 puts a foundation model at the centre of what it calls *[AI-native architecture](/entries/ai-native-architecture/)*.

## See also

[Model](/entries/model/) · [Fine-tuning](/entries/fine-tuning/) · [Parameters](/entries/parameters/) · [Scaling Laws](/entries/scaling-laws/) · [Training Cutoff](/entries/training-cutoff/) · [Frontier Dependence](/entries/frontier-dependence/) · [AI-Native Architecture](/entries/ai-native-architecture/)

## Sources

- Rishi Bommasani and others, [“On the Opportunities and Risks of Foundation Models”](https://arxiv.org/abs/2108.07258), arXiv:2108.07258, first posted August 16, 2021. The arXiv record states that the report was authored by the Center for Research on Foundation Models at the Stanford Institute for Human-Centered Artificial Intelligence. The quotations are from its abstract.
- IBM Technology, [“AI Trends 2027: What's Next for AI Agents & Agentic AI?”](https://youtu.be/2esNdX4-djY), December 21, 2026, where the term is used in passing.
