---
layout: default
kind: glossary
title: "Spec-driven Development"
permalink: /entries/spec-driven-development/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "Building software from a written specification of what it must do and how success will be judged, with a coding agent writing the code and the result checked against the document."
published: true
---

**Spec-driven development** is a way of building software in which a written specification comes first. The specification states what the software must do, what it must leave alone, and how anyone will tell that it works. A coding agent then writes the code, and the result is checked against the document.

The method answers two problems with working by chat. The same prompt is read differently by different models, and a long conversation leaves no settled record of what was decided. A specification is a file. It can be reviewed before any code exists, corrected, kept with the project, handed to a second agent, and used afterwards to judge the work. It need not be long, and it can change as the work teaches something, provided the change is written down. Tools now exist to manage it. Amazon's Kiro, released in July 2025, has the agent draft three files (requirements, design, and tasks) before it writes code. GitHub's Spec Kit, released that September, names four phases: Specify, Plan, Tasks, and Implement. GitHub calls the specification “a contract for how your code should behave”.

The idea is older than the tools. Engineers have written requirements documents for decades. What has changed is the speed of the builder. A vague requirement leaves whoever builds from it to ask a question or make an assumption. An agent can turn the assumption into working code before anyone notices that the point was never settled.

The method has costs. A full specification is more ceremony than a one-line fix deserves. Long generated documents have to be read by someone, and reading them carefully is work. Birgitta Böckeler, who tried three of the tools in 2025, wrote that small, iterative steps have been the best way to stay in control of what is being built, “so I'm very skeptical that lots of up-front spec design is a good idea, especially when it's overly verbose.” An agent can still ignore part of a specification it was given. And acceptance criteria prove nothing until somebody runs them, so the specification states the intent and *[verification](/entries/verification/)* remains a separate job.

A business student has met this document under other names: the brief, the statement of work, the terms of reference. Writing one well is the skill the Dictionary calls *[English major](/entries/english-major/)*. The entry on *[Prompt](/entries/prompt/)* says that good prompting is “less like discovering magic words and more like writing a usable specification”; spec-driven development takes that sentence literally. The contrast is with *[vibe coding](/entries/vibe-coding/)*, which moves by feel. A written requirement gives the builder and the reviewer something definite to test.

## See also

[English Major](/entries/english-major/) · [Prompt](/entries/prompt/) · [Agentic Engineering](/entries/agentic-engineering/) · [Vibe Coding](/entries/vibe-coding/) · [Verification](/entries/verification/) · [Loop Engineering](/entries/loop-engineering/) · [Incremental Construction](/entries/incremental-construction/)

## Sources

- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026, at 02:05.
- Den Delimarsky, [“Spec-driven development with AI: Get started with a new open source toolkit”](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/), GitHub Blog, September 2, 2025.
- Nikhil Swaminathan and Deepak Singh, [“Introducing Kiro”](https://kiro.dev/blog/introducing-kiro/), July 14, 2025, and Kiro's [documentation on specs](https://kiro.dev/docs/specs/).
- Birgitta Böckeler, [“Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl”](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html), martinfowler.com, October 15, 2025.
