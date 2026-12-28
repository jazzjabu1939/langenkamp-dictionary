---
layout: default
kind: glossary
title: "Streamhouse"
permalink: /entries/streamhouse/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "A data architecture in which each new event is captured, moved, refined, governed, and served continuously, so that applications and AI agents read the current state. Its shared definition was written by companies that sell such systems."
published: true
---

A **streamhouse** is a way of building data systems in which each new event is captured and refined as it happens, so that whatever reads the data sees the present state. An event may be a payment, a message, or a change to an account. The approach is set against the older habit of collecting data and processing it in batches on a schedule.

The word has a short history. Ververica, a stream-processing company, introduced it in 2023 for its own combination of three open-source projects: Apache Flink, Flink CDC, and Apache Paimon. On September 15, 2026, five companies in the same trade formed the Streamhouse Working Group and published a shared definition. They were Aiven, Confluent, Redpanda, StreamNative, and Ververica. By the definition, streamhouse architectures let organisations “capture, transport, transform, govern, and serve the current state of their business continuously, so that production applications and agents can act on it.” The group also undertook to keep the name free for anyone to use.

The five verbs are the design. IBM's video of December 2026 presents them as five “pillars”, all running continuously. Capture records the event at the moment it happens. Transport moves the event and keeps it. The video says this is done so that nothing is lost or arrives out of order. That is a property to be specified and tested in each system, and the name does not guarantee it: Ververica's own notes describe events that “arrive late and out of order” and the settings needed to handle them. Transform cleans it and joins it to what it belongs to. Govern applies quality checks and access rules during the flow and not after the fact. Serve makes the result available to the programs, agents, and people that need it. The video explains how this fits the three layers of *[medallion architecture](/entries/medallion-architecture/)*: the layers stay, and data moves through them without waiting for a scheduled job.

Two facts about the sources should be kept in view. The definition was written by companies that sell streaming systems. And IBM, whose video is this entry's other source, completed its purchase of Confluent in March 2026. The video names no product and gives no cost, failure rate, or measure of how stale is too stale. Its example is a bank.

The video ends on the right question for a buyer: how fresh does the data need to be for the decision in hand? It allows that a daily report may not need continuous updates. See *[Data Freshness](/entries/data-freshness/)*.

## See also

[Medallion Architecture](/entries/medallion-architecture/) · [Data Freshness](/entries/data-freshness/) · [Agent Memory](/entries/agent-memory/) · [Durable Workflow](/entries/durable-workflow/)

## Sources

- IBM Technology, [“How Does Medallion Architecture Deliver Real-Time Data to AI Agents?”](https://youtu.be/AM5A4yig7UY), December 27, 2026, read from the video's captions.
- Streamhouse Working Group, [Streamhouse Definition](https://www.streamhouse.com/definition/), approved September 15, 2026, read December 28, 2026.
- Confluent, [“Aiven, Confluent, Redpanda, StreamNative and Ververica Form Streamhouse Working Group”](https://www.confluent.io/blog/aiven-confluent-redpanda-streamnative-and-ververica-form-streamhouse-working-group/), September 15, 2026, for the five founders and the commitment on the name.
- Ververica, [“Streamhouse: Data Processing Patterns”](https://www.ververica.com/developers/streamhouse-data-processing-patterns), read December 28, 2026, for the introduction of the word at the Flink Forward conference of 2023, and for its section on out-of-order events. Accounts differ on the month of the introduction, so none is given here.
- IBM, [“IBM Completes Acquisition of Confluent”](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents), March 17, 2026.
