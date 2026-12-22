---
layout: default
kind: glossary
title: "Context Engineering"
permalink: /entries/context-engineering/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "Designing what an AI model is given to work with at each step: instructions, documents, examples, tools, memory, and the results of earlier steps."
published: true
---

**Context engineering** is the work of designing what an AI model is given to work with at each step: its instructions, the documents and examples it sees, the descriptions of its tools, what it is told from memory, and the results of earlier steps. All of this arrives in the model's *[context window](/entries/context-window/)*. The model brings what it learned in training, but a document or a note left outside the window cannot inform the next answer.

The name spread in June 2025. Tobi Lütke, the chief executive of Shopify, wrote that he preferred it to *prompt engineering* because it described the real skill: “the art of providing all the context for the task to be plausibly solvable by the LLM.” The researcher Andrej Karpathy agreed a few days later and called it “the delicate art and science of filling the context window with just the right information for the next step.” Anthropic's engineers describe it as “the natural progression of prompt engineering”.

The difference from prompt engineering is one of scope. Prompt engineering attends mostly to the wording of a *[prompt](/entries/prompt/)*: its instructions and the examples placed in it. In an agent, most of what the model reads was never typed by anyone in that moment. Software put it there: a standing instruction file such as *[AGENTS.md](/entries/agents-md/)*, a *[skill](/entries/skill/)* loaded because the task called for it, a tool's output, a passage fetched from a document, a note from *[memory](/entries/agent-memory/)*. Context engineering decides what that software supplies, and when.

Two failures mark the edges. Given too little, the model guesses, and a guess from a fluent model reads like knowledge. Given too much, the important line is buried, and the answer gets worse even though the window is not full. The aim is the smallest set of material that makes the task solvable.

Usage is loose. Many speakers, the IBM video among them, use *context engineering* and *[context management](/entries/context-management/)* for the same thing. The Dictionary keeps them apart. Context engineering is the design of what the model is given and of the rules for fetching and trimming it. Context management is the running of those rules while a task is under way. In practice the two overlap.

For a manager this is a familiar question: what does a capable new colleague need on the desk on the first morning in order to do this job without guessing?

## See also

[Context Management](/entries/context-management/) · [Context Window](/entries/context-window/) · [Prompt](/entries/prompt/) · [Harness](/entries/harness/) · [Skill](/entries/skill/) · [AGENTS.md](/entries/agents-md/) · [RAG](/entries/rag/) · [Context Lock-In](/entries/context-lock-in/)

## Sources

- Tobi Lütke, [post on X](https://x.com/tobi/status/1935533422589399127), June 19, 2025 (UTC).
- Andrej Karpathy, [post on X](https://x.com/karpathy/status/1937902205765607626), June 25, 2025.
- Anthropic, [“Effective context engineering for AI agents”](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), September 29, 2025.
- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026.
