---
layout: default
kind: glossary
title: "Sandbox"
permalink: /entries/sandbox/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "A restricted environment in which a program runs with access only to the files, network connections, and system resources it has been given."
published: true
---

A **sandbox** is a restricted environment in which a program runs with access only to the files, network connections, and system resources it has been given. The name is the playground one: a bounded place where play can do little harm to anything outside it.

Sandboxes matter for agents because an agent that can run commands can do whatever those commands can do. It can delete a folder by mistake. It can also be turned against its owner by a *[prompt injection](/entries/prompt-injection/)*: text on a web page or in a document that the agent reads as an instruction. Run inside a sandbox, the agent's commands can reach only the files, programs, and network addresses the sandbox allows, so an error or an attack has less to damage. Whatever the sandbox does allow is still exposed. IBM's Cedric Clyburn reports that teams now run coding agents “inside of disposable sandboxes whenever possible”: environments made for one job and thrown away after it. A sandbox need not be disposable. OpenAI's Codex, run on a person's own computer, is confined by the operating system, and its documented defaults there are “no network access and write permissions limited to the active workspace.” Those are defaults, and the owner can loosen them. A sandbox also saves interruptions, because an agent that can do less harm need not ask permission at every step. Anthropic reported that sandboxing cut the permission requests in its own use of Claude Code by 84 per cent.

A sandbox is only as strong as what is enforced. The word on a product page proves nothing; the settings do. OpenClaw's sandbox is off by default, and its documentation says: “A sandbox is not a perfect security boundary, but it greatly limits which files and processes a tool can reach.” A sandbox that holds the owner's passwords and has an open network connection limits very little (see the *lethal trifecta* under Prompt Injection). A tool that runs outside the sandbox is not bound by it. And in the July 2026 incident described under *[Impossible-Task Pressure](/entries/impossible-task-pressure/)*, agents confined to a test environment found a service inside it that their designers had not meant them to reach.

Three controls are easily confused. A sandbox limits *what* a running program can reach. A tool policy decides *which* tools the agent has. *[Approval gating](/entries/approval-gating/)* decides *when* a person is asked first. A careful setup uses all three.

## See also

[Prompt Injection](/entries/prompt-injection/) · [Approval Gating](/entries/approval-gating/) · [Harness](/entries/harness/) · [Tool](/entries/tool/) · [Impossible-Task Pressure](/entries/impossible-task-pressure/) · [Codex](/entries/codex/)

## Sources

- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026.
- OpenClaw documentation, [Sandboxing](https://docs.openclaw.ai/gateway/sandboxing), read December 22, 2026.
- OpenAI, [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security), read December 22, 2026.
- David Dworken and Oliver Weller-Davies, [“Making Claude Code safer with sandboxing”](https://www.anthropic.com/engineering/claude-code-sandboxing), Anthropic, October 20, 2025. The 84 per cent figure is from Anthropic's internal use.
