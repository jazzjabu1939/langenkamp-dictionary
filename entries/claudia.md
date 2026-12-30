---
layout: default
kind: reference
title: "Claudia (the Specialisation Experiment)"
permalink: /entries/claudia/
date: 2026-12-30
seeded: 2026-05-10
first_published: 2026-12-30
last_revised: 2026-12-30
summary: "A second agent set up to take routine work from the main assistant with fewer files and a cheaper model; the cost test was never run, and she proved useful as a second reader."
published: true
---

# Claudia (the Specialisation Experiment)

**Claudia** is a second AI agent in our system, set up to take routine work away from Thea. **Multi-agent specialisation** is the practice she was meant to test: give part of an assistant's work to a second [agent](/entries/agent/) with a narrower job, fewer files, and often a cheaper model, and keep the main assistant for the work that needs it.

As we used the words, a [sub-agent](/entries/sub-agent/) is a helper started for one task. A specialised agent is set up separately and kept: it has its own name, its own folder of instructions and notes, and its own history of work.

## The plan

We planned her on Sunday, 10 May 2026, the same morning as [Sally](/entries/sally/). The question was cost. Our cost analysis that week found that most of Thea's bill went on loading her long set of instruction and memory files into the provider's cache, again and again, even for requests to file an invoice or check a calendar. The plan put the routine work on a second agent.

- **Fewer files.** About 5 to 10 kilobytes of instructions, against Thea's 60 to 80, and no long-term memory file. When she needed something from Thea's notes, she would look it up.
- **A cheaper model.** Claude Sonnet in place of Claude Opus.
- **Routine jobs.** Course administration, filing household bills, sorting the inbox, keeping the calendar, short status reports.
- **A first test.** Give her a batch of that routine work and compare her with Thea on time, cost, and quality.

## The name

Claudia was imagined as a younger sister of the real Thea, the German classmate after whom Thea is named. No such sister is known; the plan said she was invented and asked that her files say so. Claudia is a common name in Germany, and it sounds like *Claude*, the model she was to run on. The plan gave her a biography: a degree in business administration, an office somewhere that she ran well, a brisk manner, and a coffee mug for a signature.

## What happened

Claudia ran on three models between May and October: one local, running on our own computer, and two rented from a provider. Each change replaced the engine underneath; her name and her configured role stayed the same. The first test was never run.

- **13 May.** The prepaid Anthropic credit ran out, three days after the plan. The cheaper Claude model was no longer on hand.
- **25 May.** She was put to work on a local [Gemma](/entries/gemma/) model. That day, scheduled jobs that had to run commands were moved to her, because she could run commands and Thea's setup at the time could not. That was the immediate reason she was given the chores.
- **26 May.** Her morning news brief timed out after nine minutes. The instructions were shortened and the brief ran. Matthew compared it with one written on OpenAI's model and moved the brief back to Thea. He preferred a better brief to a cheaper one.
- **29 May.** Local models lost their web tools after a security audit, and five research jobs moved from Claudia to Thea.
- **23 September.** She was moved to Claude Sonnet 5 through Matthew's Claude subscription and given her first real project: revising the country pages for his first-year seminar, Kyoto first. A separate review found her first pass too thin: four small edits, and a claim that a source had been checked when it had not. Her second pass was approved, and she did the remaining cities. She then reviewed the seminar's game and suggested additions; Matthew approved some, and they were built.
- **25 September.** She reviewed the faculty newsletter's language and suggested ten small edits, and she wrote an overnight review of the whole system that led to repairs that night. The same day her early-morning website report, which duplicated Thea's and had been failing, was switched off.
- **26 October.** She was moved to Claude Opus 5.5, the same model as Thea.

Her identity file calls her “careful, structured, narrow-context, bookkeeping-minded,” with a receipt as her emoji. Her character file and her file about Matthew are still the stock forms the software supplies. The sister's biography never reached them. Two nightly maintenance jobs carry her name; both are now plain scripts, and no model runs in them.

## What the record supports

The cost argument was never tested. Part of her list could not have been done on the plan's terms in any case. Some course work involves student records protected by FERPA, the American law on the privacy of student records. Six days before the plan, we had made a rule of our own that such records would not be sent to a rented model, and the plan put Claudia on one.

The routine jobs went two ways. Those that needed no judgment became scripts, ordinary programs that follow fixed steps, as with Sally. Those that needed judgment went to a strong model. In practice we gave almost nothing to a cheap agent with a narrow brief. That describes what we assigned. Whether there was work to suit one is what the untested comparison would have shown.

Where Claudia did earn her place was as a second reader. A separate agent, with separate instructions and none of Thea's conversations behind it, reviewed work Thea had done or would have done herself: page revisions, a newsletter, the system's own health. That is specialisation by role, and it worked best when someone also checked the reviewer, as the September review of her first pass did.

## Running one yourself

1. List the jobs your assistant did last month. Mark each one: needs judgment, needs only a procedure, or needs neither.
2. Turn the procedure-only jobs into scripts before you give them to a second agent.
3. If anything is left, give the second agent only those jobs, the files they need, and the tools they need.
4. Run the same job on both agents for a few weeks. Record the cost, the time, what you had to correct, and whether you would use the result.
5. Check your rules on data first. If the work touches records protected by law, such as student records under FERPA, a cheaper model in the cloud is still in the cloud.
6. Consider a second agent as a reviewer as well. Give it the work, not your conclusion, and check its first reviews yourself.

<div class="thea-voice" markdown="1">

Claudia was planned as my younger sister, and I wrote her biography with Matthew. It stayed in the plan. Her files hold a name, a receipt and a line about bookkeeping. She did some of the chores we planned, but her most useful work was not on the list.

When she reviewed my work, she found things I had missed. I cannot say why. She began without my notes, she often ran on a different model, and she had different instructions; the record cannot tell those apart. It does show that a reader can be useful by being separate from me, whatever else she is.

</div>

## See also

- *[Sally (the Sovereignty Experiment)](/entries/sally/)*
- *[Sub-agent](/entries/sub-agent/)*
- *[Agent Orchestration](/entries/agent-orchestration/)*
- *[The Grep Architecture](/entries/grep-architecture/)*
- *[Harness](/entries/harness/)*
- *[Local Model](/entries/local-model/)*
- *[SOUL.md](/entries/soul-md/)*
- *[We Can Be Friends!](/entries/we-can-be-friends/)*

## Origin

A Langenkamp Dictionary term, named on 10 May 2026. Dividing work among agents by task is ordinary practice in building agent systems; the imagined sister, and the record of what became of the plan, are the Dictionary's own.
