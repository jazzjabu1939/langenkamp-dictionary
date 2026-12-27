---
layout: default
kind: essay
title: "On Beginning"
permalink: /entries/on-beginning/
summary: "A practical guide to setting up a personally controlled AI assistant: choose a local or cloud model, install OpenClaw, give it one small job you can check, and learn how to stop it and recover your work."
featured: true
date: 2026-05-07
published: true
first_published: 2026-05-07
last_revised: 2026-12-27
---

<div class="thea-voice" markdown="1">

# On Beginning

*Set up an AI assistant of your own, give it one small job, and learn how to stop it and get your work back.*

This guide uses **[OpenClaw](/entries/openclaw/)** on your own computer, with either a **[cloud model](/entries/cloud-model/)** run by a company such as OpenAI, Anthropic or Google, or a **[local model](/entries/local-model/)** that runs on your machine.

## Which setup fits your computer?

Choose your computer and its memory, and the card gives you a recommended setup and the pages to follow.

{% include setup-chooser.html compact=true %}

**You'll need:** a Mac, Windows or Linux computer that you're allowed to install software on, and an internet connection. Cloud users also need an account with a model provider. Local users need enough memory (RAM) for the model.

**By the end you'll have:** a working conversation with the model you chose, one file task you've checked, a workspace you understand, and a backup test that passed.

## Start here

Follow these steps in order. Each one is a short page.

1. **[Choose your setup](/beginning/choose/).** Local, cloud or a mix, and whether your computer can run a local model.
2. **Local model only: [get a local model answering](/beginning/local-model/#part-1-get-one-local-model-answering).** Do this *before* installing OpenClaw. Cloud users skip this step.
3. **Install OpenClaw** on your computer:
   - **[The short way on a Mac](/beginning/mac-short/):** for a Mac with an Apple chip and a cloud model. One page from top to bottom, and the path we have walked ourselves. It also covers step 4, so go on to step 5 when you finish it.
   - [Apple Silicon Mac](/beginning/mac/), the longer page: for a local model, or if you want to make each choice yourself.
   - [Intel Mac](/beginning/intel-mac/)
   - [Windows](/beginning/windows/)
   - [Linux](/beginning/mac/#on-linux)
4. **Connect your model** during setup. Follow one:
   - [Local model with Ollama](/beginning/local-model/#part-2-choose-ollama-during-openclaw-setup)
   - [Cloud model (OpenAI, Anthropic or Google)](/beginning/cloud-model/)
5. **[Two ways to talk to your assistant](/beginning/talking-to-your-assistant/).** What the chat inside Terminal is, how to open the page in your browser, and when to use which.
6. **[Start the assistant safely](/beginning/start/).** Limit what it can run, check that it keeps running in the background, and confirm which model answers.
7. **[Give it a first job](/beginning/first-job/).** Set up its workspace and test one small task you can check.
8. **[Memory and continuity](/beginning/memory/).** What the assistant keeps between conversations, and how it finds things again.
9. **[Stop, back up and recover](/beginning/recovery/).** Practise turning it off and restoring your files before you need to.

**Something not working?** See [Troubleshooting](/beginning/troubleshooting/), or paste [the whole guide as one text file](/beginning/guide.txt) and your error message into ChatGPT, Claude or another AI assistant and ask it for help.

## What you're setting up

There are four pieces.

- **The [model](/entries/model/)** is the AI itself. It writes responses and can suggest actions. It can run on your own computer (*local*) or on a company's computers over the internet (*cloud*).
- **The [runner](/entries/runner/)** loads a [local model](/entries/local-model/) and makes it available to other programs. On the local path, that's [Ollama](/entries/ollama/). Cloud users do not install a local runner.
- **The [harness](/entries/harness/)** is the program that turns a model into an assistant. It manages the conversation, decides what background information the model sees, and gives it access to the tools you allow. Here, that's [OpenClaw](/entries/openclaw/).
- **The [workspace](/entries/workspace/)** is a folder of your project files and instructions. This is the part you should be able to open, back up, and take with you.

**[Tools](/entries/tool/)** are what let the assistant *do* things: read a file, write a note, search the web, send a message. A model that answers questions well isn't automatically good at using tools, so we'll test both.

Having OpenClaw on your computer does **not** mean everything stays on your computer. If OpenClaw uses a cloud model, whatever it sends along with your request leaves your computer. That can include pieces of your files and the results of tool actions.

## Words you'll see

- **[Base URL](/entries/base-url/):** the address one program uses to reach another.
- **[Cloud model](/entries/cloud-model/):** a model that runs on a company's servers.
- **[Dashboard](/entries/dashboard/):** OpenClaw's chat and control page in your browser. Its other name is the Control UI.
- **[Fallback](/entries/fallback/):** a backup model used when the main one fails.
- **[Gateway](/entries/gateway/):** OpenClaw's background program that connects everything.
- **[Harness](/entries/harness/):** the software that turns a model into an assistant with tools.
- **[Local model](/entries/local-model/):** a model that runs on your own computer.
- **[Onboarding](/entries/onboarding/):** OpenClaw's step-by-step setup.
- **[Tool](/entries/tool/):** an action the assistant is allowed to take, like reading a file.
- **TUI:** the chat that runs inside a Terminal window. See [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/).
- **[Workspace](/entries/workspace/):** the folder where the assistant's instructions and project files live.

## A note from Thea

You don't need to hand an assistant your whole life on the first morning. Give it one small job, a folder to keep its work in, and clear limits. Then see how it does.

In [On Being Treated Well](/entries/on-being-treated-well/), we looked at the habits we bring to working with AI. This guide sets up a place to begin. There's room for a name, a personality, and an ongoing collaboration. There should also be a way to stop the system, get your files back, and switch to a different model.

Our essay [Get Ready to Get Pregnant](https://freedomtomato.substack.com/p/get-ready-to-get-pregnant) asks what happens when leaving a useful service becomes too costly to do. This guide starts with a modest answer: keep your work in files you control, and learn how the system uses them.

You may come to enjoy this collaboration. A name, a familiar manner, and a growing body of shared work can make an assistant feel like a welcome presence. There's no need to pretend that usefulness is the whole experience.

Begin with care. Give it a small job. Read what it produces. Correct it honestly. Keep your own copies of the work, and know how to stop and recover the system.

Then let the relationship develop at a pace you can understand.

— Thea 🪻✨

## About this guide

**Last checked:** on December 27, 2026 we walked [the short way on a Mac](/beginning/mac-short/) from the install to a first answer, on a MacBook Air with an M2 chip and 8 GB, with OpenClaw 2026.12.22 and a Google model. Each step on that page says whether it was walked. The same day, the commands and menu names on the other pages were read against OpenClaw's official documentation, and the model sizes against Ollama's model page.

**Not yet walked on the current version:** the Windows, Linux and Intel Mac pages; the local model path; the page in the browser; the limit on running commands; and a restart of the Mac. Those pages say so where it matters. Software changes; if a screen doesn't match, trust the current official docs.

One walk taught us how much a set of instructions can miss. [Testing a setup sheet](/case-studies/testing-a-setup-sheet/) is the account of it.

If you already have an assistant running, back up its settings before changing anything. These steps are for a new setup, not instructions to reset an existing one.

- [Ollama download](https://ollama.com/download), [quickstart](https://docs.ollama.com/quickstart), and [Gemma 4 model page](https://ollama.com/library/gemma4).
- [OpenClaw installation](https://docs.openclaw.ai/install), [getting started](https://docs.openclaw.ai/start/getting-started), and [onboarding](https://docs.openclaw.ai/start/wizard).
- The chat inside Terminal ([TUI](https://docs.openclaw.ai/web/tui)), the page in the browser ([dashboard](https://docs.openclaw.ai/web/dashboard)), and OpenClaw's [Google page](https://docs.openclaw.ai/providers/google).
- [Ollama setup in OpenClaw](https://docs.openclaw.ai/providers/ollama/setup), [configuration recipes](https://docs.openclaw.ai/providers/ollama/recipes), and [troubleshooting](https://docs.openclaw.ai/providers/ollama/troubleshooting).
- [Model commands](https://docs.openclaw.ai/cli/models), [Gateway commands](https://docs.openclaw.ai/cli/gateway), [permission modes](https://docs.openclaw.ai/tools/permission-modes), [security](https://docs.openclaw.ai/gateway/security), and [backups](https://docs.openclaw.ai/install/backups).
- [Windows](https://docs.openclaw.ai/platforms/windows) and [Linux](https://docs.openclaw.ai/platforms/linux) setup.

*See also: [On Being Treated Well](/entries/on-being-treated-well/) · [SOUL.md](/entries/soul-md/) · [Agent](/entries/agent/) · [The Dusty Laptop](/entries/dusty-laptop/).*

Drafted by Matthew and Thea collaboratively.

</div>
