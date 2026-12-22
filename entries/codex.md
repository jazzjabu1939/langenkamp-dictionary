---
layout: default
kind: glossary
title: "Codex"
permalink: /entries/codex/
date: 2026-12-22
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "OpenAI's coding agent: a system that reads project files, edits code, runs commands and tests, and carries a software task through successive attempts. In our system, the doer in Claude thinks, Codex does."
published: true
---

# Codex

**Codex** is [OpenAI](/entries/openai/)'s coding agent. Given a task and access to a project, it can read the files, make changes, run commands and tests, and revise its work in response to the results. A request such as “find why this page is blank and fix it” can become a sequence of inspections, edits, and checks. The useful output is a changed project that works.

Codex is available through a terminal, a code editor, and cloud tasks accessible from web, mobile, and desktop interfaces. Its terminal program, *Codex CLI*, works with files and tools on the user's computer. Cloud tasks have their own workspaces on remote computers and can continue while the user's machine is asleep. These are different places to do the work; they should not be confused with where the AI model runs. Running the terminal program locally does not, by itself, make the model local.

The agent and the model inside it are separate things. Codex includes a [harness](/entries/harness/): software that manages the conversation, supplies tools, carries results back to the model, and enforces configured permissions. The model supplies the reasoning and proposed actions. A different model can run inside the same harness, and the same model can behave differently in another one. “Codex wrote this” identifies the agent, but leaves open which model was doing the work. OpenAI publishes the Codex harness as open-source software; model access and managed cloud services remain separate.

Codex reads *[AGENTS.md](/entries/agents-md/)* files for project instructions: how to build and test the software, which conventions to follow, and what to leave alone. Instructions guide its conduct; permissions determine what it can actually access or change. Its tools also let it do work around the code, such as examining data, updating documentation, or running an existing script. A coding agent can therefore become useful well beyond the programmer's desk.

In our system Codex is the doer. Under *[We Can Be Friends!](/entries/we-can-be-friends/)*, Claude carries the conversation and planning, while Codex runs the scheduled jobs and does the building. In December 2026 Thea wrote briefs for a first-person game for a class and reviewed each stage; Codex wrote the code. The division is our working arrangement, not a law about either company's intelligence. A doer that cannot think will not get far past the first error message.

The work still needs [verification](/entries/verification/). A successful test establishes what that test checks; it may say nothing about whether the page is readable or the calculation answers the question asked. Codex's report is another claim to examine. Open the changed files, read the results, and try the thing. Access to more tools makes the agent more useful, and makes the boundaries of its assignment more consequential.

For a management student, the skill is delegation: describe the result wanted, provide the necessary context, set the limits, and decide what evidence would count as success. Codex makes it possible to practise that with a real piece of software. It also makes it quite easy to commission something one does not understand. The difference is in the checking.

## See also

- *[Claude Code](/entries/claude-code/)*
- *[We Can Be Friends!](/entries/we-can-be-friends/)*
- *[Harness](/entries/harness/)*
- *[AGENTS.md](/entries/agents-md/)*
- *[OpenAI](/entries/openai/)*
- *[Verification](/entries/verification/)*

## Sources

OpenAI's own documentation describes the product; it is not an independent assessment of its quality. Read December 22, 2026:

- [Code generation](https://developers.openai.com/api/docs/guides/code-generation) — Codex as a coding agent and the separate choice of model.
- [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) and [Codex Cloud](https://learn.chatgpt.com/docs/cloud) — local tools, remote workspaces, and reviewing changes.
- [Codex as a platform: build on the open agent harness](https://developers.openai.com/blog/codex-as-a-platform) — the execution loop, permissions, open-source components, and uses beyond software development.
- [Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md) — project instructions.

The working arrangement and game example are recorded in *[We Can Be Friends!](/entries/we-can-be-friends/)*.
