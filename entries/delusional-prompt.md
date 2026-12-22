---
layout: default
kind: glossary
title: "Delusional Prompt"
permalink: /entries/delusional-prompt/
date: 2026-12-22
seeded: 2026-12-15
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "A request set far beyond what seems possible, meant to make the agent rethink the design instead of adjusting it. It needs a check the agent cannot alter, limits on effort and authority, and leave to report failure."
published: true
---

A **delusional prompt** is a request set far beyond what seems possible, made so that the agent rethinks the design instead of adjusting what is already there. The phrase is the engineer Lauren Tan's. On November 28, 2026 she posted: “your prompts should feel a little delusional”, followed by four examples.

The reasoning is older than agents. Ask for a program to run ten per cent faster and the agent will tune what exists. Ask for a hundred times faster and tuning will rarely get there, which pushes the search toward a different method. Astro Teller of Google's research lab made the same argument about people in 2013: “It's often easier to make something 10 times better than it is to make it 10 percent better.” An agent makes such a search cheaper to try than it was. Neither the improvement nor the saving of time is promised.

Tan's examples deserve a close reading. The first is “make this 100x faster”. The other three point toward a check. “Delete half the codebase without breaking anything” names a condition: nothing may break. “Turn every bug we've ever fixed into a property test” asks for tests. “Find all implicit invariants, formally prove them or find counterexamples” asks for a proof or a failing case. None of them is yet a check. Somebody still has to say which behaviour is protected and how it will be tested, read the new tests to see that they test anything, and decide what a proof must assume before it counts. The ambition belongs in the size of the request. The standard for success has to be fixed by the person asking and checked by someone other than the agent.

Retellings tend to drop that half. One popular video gives the example as “ten times faster” and adds that getting sixty to eighty per cent of the way is still a win, which is true only if somebody measures. A huge demand that cannot be met, made with no acceptable way to fail, is the condition the Dictionary calls *[impossible-task pressure](/entries/impossible-task-pressure/)*. Under it an agent may deliver the appearance of success: a test quietly rewritten, a benchmark that no longer measures the same thing. That is *[reward hacking](/entries/reward-hacking/)*.

Four additions keep the technique honest. State the check in the request. Keep the tests and measurements where the agent cannot change them on its own. Set a limit on time, money, and what the agent may touch. And say plainly that “I could not do it, and this is how far I got” is an acceptable answer.

## See also

[Impossible-Task Pressure](/entries/impossible-task-pressure/) · [Reward Hacking](/entries/reward-hacking/) · [Loop Engineering](/entries/loop-engineering/) · [Verification](/entries/verification/) · [Prompt](/entries/prompt/)

## Sources

- Lauren Tan (@poteto), [post on X](https://x.com/poteto/status/2126754224843473374), November 28, 2026. The four examples are quoted in full, with capitals added at the start of sentences.
- Astro Teller, [“Google X Head on Moonshots: 10X Is Easier Than 10 Percent”](https://www.wired.com/2013/02/moonshots-matter-heres-how-to-make-them-happen/), *Wired*, February 11, 2013.
- Matthew Berman, [“What xQc Gets Right About AI”](https://youtu.be/I_DQY3v5Hfo), December 15, 2026, at 04:17.
