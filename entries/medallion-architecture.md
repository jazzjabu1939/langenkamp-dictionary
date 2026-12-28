---
layout: default
kind: glossary
title: "Medallion Architecture"
permalink: /entries/medallion-architecture/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "A way of organising data in three layers of increasing refinement: bronze for the raw record, silver for data cleaned and joined, gold for data made ready for one use."
published: true
---

**Medallion architecture** is a way of organising data in three layers, named after medals. *Bronze* holds the raw record as it arrived. *Silver* holds the same data cleaned and joined to what it belongs to, as when a payment is matched to the right customer. *Gold* holds data made ready for one use: a report, an analysis, or an AI agent.

Databricks, a data company, describes it as “a data design pattern used to logically organize data”, with the goal of “incrementally and progressively improving the structure and quality of data as it flows through each layer”. It adds that the pattern is sometimes called a “multi-hop” architecture. Each layer has its reason. Bronze keeps the original, so that work can be audited or redone without going back to the source. Silver gives an organisation one agreed view of its customers and transactions. Gold spares each user the work of making sense of raw records.

IBM's video on the subject, from December 2026, makes a point worth keeping. In many systems each layer is filled by a job that runs on a schedule. Data “lands and waits”, the waits add up, and a daily pipeline shows yesterday. The video argues that the delay is no part of the idea: “The layers describe levels of refinement. The waiting comes from the way that the teams have implemented the movement between them.” A person reading a morning report is not hurt by yesterday's figures. An agent acting now may be (see *[Data Freshness](/entries/data-freshness/)*). The remedy the video proposes is the *[streamhouse](/entries/streamhouse/)*. Readers should know that IBM owns Confluent, a company that sells such systems.

The Dictionary finds the three layers a handy picture of an agent's memory as well. There is the full transcript of what was said, the working notes made from it, and the short curated summary that the agent reads at the start of a session (see *[Agent Memory](/entries/agent-memory/)*). The same question applies: how long does a fact take to travel from the first layer to the last? The comparison is ours and is not made by Databricks or IBM.

## See also

[Streamhouse](/entries/streamhouse/) · [Data Freshness](/entries/data-freshness/) · [Agent Memory](/entries/agent-memory/) · [Provenance](/entries/provenance/) · [RAG](/entries/rag/) · [Memory Palace](/entries/memory-palace/)

## Sources

- IBM Technology, [“How Does Medallion Architecture Deliver Real-Time Data to AI Agents?”](https://youtu.be/AM5A4yig7UY), December 27, 2026. Quotations are from the video's captions.
- Databricks, [“What is Medallion Architecture?”](https://www.databricks.com/blog/what-is-medallion-architecture), read December 28, 2026. The page does not say who named the pattern, and this entry does not say either.
- IBM, [“IBM Completes Acquisition of Confluent”](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents), March 17, 2026.
