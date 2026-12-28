---
layout: default
title: "Choose your setup"
permalink: /beginning/choose/
description: "Pick your computer and its memory to get a recommended setup, then read why: local or cloud, and what your computer can run."
---

*Part of [On Beginning](/entries/on-beginning/). Step 1 of 9.*

# Choose your setup

*For anyone deciding between a local model, a cloud model, or a mix of the two.*

## Start with your computer

Choose your computer and its memory. Tick the box if you plan to work with restricted records, such as other students' grades or patient records. The card then gives a recommended setup, the reason, what it costs, the pages to follow in order, and whether we have walked that path ourselves.

{% include setup-chooser.html %}

The recommendations are deliberately cautious. Where we have not tried a path on a kind of computer, the card says so. The box is about records under a rule. If you would simply like your own material to stay on your computer, you can still set up a local model. The sections below give the reasoning.

**Last checked:** model names and download sizes were read from Ollama's [Gemma 4 page](https://ollama.com/library/gemma4) on December 27, 2026.

## Where should the model run?

**Local:** the model runs on your own machine. You need enough memory (RAM) and storage, but no account with an AI company and no per-use charges. It isn't entirely free: you pay in hardware, electricity, and your own time.

**Cloud:** a company runs the model for you. You may get stronger results on hard tasks without buying a bigger computer. In exchange, you depend on an internet connection, the company's rules, and its prices, and your messages go to that company.

**Hybrid:** keep your workspace on your machine and send selected tasks to a cloud model. This can be practical, but keeping files locally doesn't stop their contents from being sent with a cloud request. Decide ahead of time what material is allowed to leave.

## Which path should I follow?

- **Cloud model on a Mac with an Apple chip:** follow [The short way on a Mac](/beginning/mac-short/). It is one page, and it is the path we have walked ourselves.
- **Cloud model on another computer:** go straight to installing OpenClaw for your computer ([Intel Mac](/beginning/intel-mac/), [Windows](/beginning/windows/), or [Linux](/beginning/mac/#on-linux)), then follow [Connect a cloud model](/beginning/cloud-model/). OpenAI, Anthropic and Google are examples. Your computer runs OpenClaw and keeps the workspace, while the provider runs the model.
- **Local model:** first [get a local model answering](/beginning/local-model/#part-1-get-one-local-model-answering), then install OpenClaw, then connect the model during setup. This needs enough memory and a supported Ollama installation.

A cloud model can be a practical first choice for an older Intel Mac or a modest Windows or Linux computer. You do not need enough RAM to load that cloud model locally, though your computer must still support OpenClaw.

Web search, messaging apps, cloud syncing, and online memory services are each separate connections. Leave all of them off for your first experiment, where setup lets you. "I'm using a local model" and "my whole system is offline" are two different claims.

## Will my computer run a local model?

**If you chose a cloud model, you can skip this section.** You do not need to download Gemma or install Ollama.

OpenClaw itself needs little memory. The model is what's demanding. Before downloading anything, check your computer's RAM and free storage:

- **Mac:** **Apple menu → About This Mac**, and **System Settings → General → Storage**.
- **Windows:** **Settings → System → About**, and **Settings → System → Storage**.
- **Linux:** your distribution's system-information and disk-usage tools.

Gemma 4, the family used in this guide, includes local models named `gemma4:e2b`, `gemma4:e4b`, `gemma4:12b`, `gemma4:26b`, and `gemma4:31b`. Start with a smaller model if memory is limited.

| Model | Download size on Ollama's page |
|---|---|
| `gemma4:e2b` | 4.6 to 7.5 GB |
| `gemma4:e4b` | 6.6 to 9.5 GB |
| `gemma4:12b` | 7.7 to 8.0 GB |
| `gemma4:26b` | 16 to 19 GB |
| `gemma4:31b` | 19 to 20 GB |

Ollama gives a range for each model because the download comes in more than one format.

**With 8 GB or less, plan on a cloud model.** The smallest download above is more than half of that memory before the model has read a word of your work.

**If you try a local model on a 16 GB computer, start with the small `gemma4:e2b`.** It is a starting experiment, not a promise of good tool use. Keep other large applications closed and test one short request first. Do not start with `gemma4:31b` on a 16 GB machine.

**With 24 GB or more on a Mac with an Apple chip,** a larger model is worth trying after you have a cloud model working: `gemma4:12b` at 24 to 36 GB, `gemma4:26b` at 48 to 64 GB, `gemma4:31b` at 96 GB or more. We run one on a MacBook Pro with 128 GB. We have not tried the sizes in between, so treat those pairings as starting estimates taken from the download sizes. A model needs more memory as a conversation grows, and Ollama's [context length page](https://docs.ollama.com/context-length) explains the settings involved.

**On Windows and Linux, memory alone does not decide it.** How fast a local model answers depends on the graphics card. Ollama lists the cards it supports on its [hardware page](https://docs.ollama.com/gpu). Start with a cloud model and add a local one afterwards.

Download size is not a RAM requirement. Our installed `gemma4:31b` download occupies about 19 GB on disk, and running it needs additional memory for the conversation and other work. Check the current [Ollama model page](https://ollama.com/library/gemma4), choose a model with tool support, and begin with a short task. More memory gives you room for larger models; it does not guarantee better answers.

You don't need a 128 GB computer to begin. Don't buy one until you've found out whether a smaller setup can handle your work.

### Older Intel Macs

In **About This Mac**, look for **Processor: Intel** rather than **Chip: Apple M…**. The current Ollama Mac release requires **macOS Sonoma 14 or newer** and supports Intel Macs using the **CPU only**; Apple Silicon also has GPU support. An Intel Mac may therefore answer slowly even when the model fits in memory. Check the [current Ollama Mac requirements](https://docs.ollama.com/macos) before installing.

Our companion article, [The Dusty Laptop](/entries/dusty-laptop/), looks at how an older machine can become a useful starting point. An older laptop can run OpenClaw while using a cloud model you deliberately choose. That's a perfectly good setup; it just isn't a local-only one.

### Chromebooks, tablets and managed computers

If you have a Chromebook, a tablet, or a managed computer that blocks installation, pause here. If you are following this guide for a class, ask your instructor which alternative is available: a lab computer, an approved remote environment, or a permitted cloud service. Do not assume you must buy hardware or a subscription. A remote environment is not local to your laptop; check where your work will be stored and processed.

The same advice holds if some of your material must not leave your computer and your computer cannot run a local model. Keep that material out of the assistant, and ask your instructor which route is approved for it.

---

**Next:** cloud users on a Mac with an Apple chip, [the short way on a Mac](/beginning/mac-short/). Local model users, [get a local model answering](/beginning/local-model/#part-1-get-one-local-model-answering). Other cloud users, install OpenClaw on your [Intel Mac](/beginning/intel-mac/), [Windows](/beginning/windows/) or [Linux](/beginning/mac/#on-linux) computer. The longer [Apple Silicon Mac](/beginning/mac/) page is there if you want to make each choice yourself.

**Related:** [Local Model](/entries/local-model/) · [Model](/entries/model/) · [The Dusty Laptop](/entries/dusty-laptop/) · [Troubleshooting](/beginning/troubleshooting/)
