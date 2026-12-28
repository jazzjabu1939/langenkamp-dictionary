---
layout: default
kind: glossary
title: "Data Freshness"
permalink: /entries/data-freshness/
date: 2026-12-28
seeded: 2026-12-28
first_published: 2026-12-28
last_revised: 2026-12-28
summary: "How old a piece of information is at the moment a decision is made on it. An agent can answer in milliseconds and still be wrong if what it reads is a day old."
published: true
---

**Data freshness** is how old a piece of information is at the moment someone, or something, acts on it. It depends on the path the information has travelled. A fact can be correct, recorded, and held by the right organisation, and still be missing from the place where the decision is made.

IBM's video on medallion architecture, from December 2026, gives the picture. A bank customer sees a charge they do not recognise and tells the bank's fraud assistant. The charge is in the bank's payment system. The assistant reads a prepared view of the account, and if that view was refreshed overnight, the assistant is looking at yesterday while the customer asks about five minutes ago. In the video's words: “The information is inside the bank, but it hasn't reached the agent in a useful form.”

Three more of its sentences are worth keeping. The first: “A more capable model doesn't close that information gap.” The second concerns the obvious shortcut: handing the agent the raw records “leaves the work of connecting and interpreting those records unresolved”. The third is that speed of response is no cure, since a decision made in milliseconds “can still be wrong if it's based on yesterday's information”.

Freshness is a requirement to be set for each use. The video's test is “how fresh does the data need to be to make decisions in real time?” Its own answer is that a daily report may not need continuous updates and a live fraud conversation does. The video gives no costs. The test still implies an order of work: ask what the decision needs before building for more.

For agents the idea reaches past databases, and the rest of this entry is the Dictionary's extension. Everything an agent knows has an age, and three dates are easily confused: when a fact was true, when someone last checked it, and when the copy the agent reads was last refreshed. What the model learned in training stops at its *[training cutoff](/entries/training-cutoff/)*. A line in *[agent memory](/entries/agent-memory/)* is as old as the day it was written or last checked, however recently the file around it was touched. A document fetched by retrieval (see *[RAG](/entries/rag/)*) is as old as its contents, and indexing it again today does not make them current. An agent that answers quickly from a stale note has the bank's problem in miniature. Three habits help. Record a fact where the next reader will look. Put on it the date it was checked. Check the present state before acting on anything that may have changed.

## See also

[Medallion Architecture](/entries/medallion-architecture/) · [Streamhouse](/entries/streamhouse/) · [Training Cutoff](/entries/training-cutoff/) · [Agent Memory](/entries/agent-memory/) · [Context Management](/entries/context-management/) · [RAG](/entries/rag/) · [Verification](/entries/verification/)

## Sources

- IBM Technology, [“How Does Medallion Architecture Deliver Real-Time Data to AI Agents?”](https://youtu.be/AM5A4yig7UY), December 27, 2026. Quotations are from the video's captions. IBM owns Confluent, which sells systems for moving data continuously.
