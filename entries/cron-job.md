---
layout: default
kind: glossary
title: "Cron Job"
permalink: /entries/cron-job/
date: 2026-12-22
seeded: 2026-10-12
first_published: 2026-12-22
last_revised: 2026-12-22
summary: "A task a computer is set to start automatically at fixed times. Neither the schedule nor a successful start shows that the task worked."
published: true
---

A **cron job** is a task that a computer starts automatically at set times: every morning at seven, every hour, on the first of the month. The name comes from *cron*, the scheduling program that has shipped with Unix systems since the 1970s. The word is a misspelling. Ken Thompson, one of the creators of Unix, is reported to have explained it years later: “cron comes from the prefix (greek?) for time. it should have been chron, but i never could spell.” People now use the term for any scheduled task, whether or not cron itself is running it.

In cron, a schedule is one line in a file called a *crontab*. Five fields give the minute, hour, day of the month, month, and day of the week, and the command follows. The fields `0 7 * * *` mean seven o'clock every morning, by the clock of the machine that runs the job.

Scheduled jobs are how an agent comes to work without being asked. A morning report, a nightly backup, and a weekly reading list are each a job that wakes the agent at a set time with a set instruction. OpenClaw calls these *automations*. A *[heartbeat](/entries/heartbeat/)* is the looser relative: it wakes the agent to ask whether anything needs attention, where a cron job does one named task.

A schedule says when a task should start. It cannot start a task on a machine that is asleep or switched off, and it says nothing about how the task ended. The job runs with nobody watching, often with fewer programs and permissions than the person has at the keyboard, and on a machine that has changed since the job was written. In December 2026 a routine software update on our system removed a program that the weather chart depended on. The job started on time six times between a Friday evening and a Monday morning and failed each time. A job is finished when its result has arrived and been checked. Each scheduled job therefore needs two things besides its schedule: a check that the result exists, and a plain message to a person when it does not.

## See also

[Heartbeat](/entries/heartbeat/) · [Durable Workflow](/entries/durable-workflow/) · [Verification](/entries/verification/) · [Bash](/entries/bash/) · [Exit Code](/entries/exit-code/) · [Agent Maintenance](/entries/agent-maintenance/)

## Sources

- IBM Technology, [“5 Concepts to Know for Coding with AI Agents”](https://www.youtube.com/watch?v=hTAWHgQI4xg), presented by Cedric Clyburn, October 12, 2026, which lists “cron jobs and event triggered actions” among the things a coding agent can be given.
- OpenClaw documentation, [Automations](https://docs.openclaw.ai/automation/cron-jobs), read December 22, 2026.
- The `crontab(5)` manual page, for the five fields. A manual page for cron dated October 1974 survives in the [Sixth Edition Unix manual](https://www.tuhs.org/cgi-bin/utree.pl?file=V6/usr/man/man8/cron.8).
- Doug McIlroy, [message to the Unix Heritage Society mailing list](https://www.tuhs.org/pipermail/tuhs/2015-December/007921.html), December 2015, relaying Thompson's reply to Brian Kernighan. This is a report of a private email, and other accounts of the name exist.
- The weather-chart example is from our own records.
