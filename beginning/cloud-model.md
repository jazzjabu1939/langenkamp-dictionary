---
layout: default
title: "Connect a cloud model"
permalink: /beginning/cloud-model/
description: "Connect OpenClaw to a cloud model from OpenAI, Anthropic or Google during setup, and check which account is being billed."
---

*Part of [On Beginning](/entries/on-beginning/). Step 4 of 9.*

# Connect a cloud model

*For readers who chose a [cloud model](/entries/cloud-model/), run by a provider such as OpenAI, Anthropic or Google. You do **not** need Ollama, Gemma, or the `127.0.0.1:11434` address.*

The provider supplies the model. Your workspace can stay on your computer, but your prompts, and any file contents or tool results included with them, are sent to that provider.

**How this page was checked.** The Google route was walked by us on December 27, 2026, on a Mac (OpenClaw 2026.12.22). The OpenAI and Anthropic routes were read against OpenClaw's documentation on the same day and have not been walked on that version.

## During OpenClaw setup

1. At setup's first menu, the quick choice is enough. The documentation calls it **Quick start**; the menu we met called it **QuickStart (recommended)**. Your install page explains the two menus.
2. Choose **OpenAI**, **Anthropic** or **Google**, not Ollama. Choose the account connection you intend to use, not simply the first login OpenClaw detects.
3. **Check how you'll be billed before signing in.**
   - OpenAI offers API-key access billed through its Platform account. OpenClaw also documents ChatGPT/Codex subscription sign-in for eligible accounts.
   - Anthropic offers usage-based API access. OpenClaw also documents a Claude CLI route for people with an installed, signed-in Claude Code client. If you have not installed Claude Code, use the API route.
   - Google offers an API key through Google AI Studio. OpenClaw's documentation says its default Google model, `google/gemini-4-carbon`, requires a paid project. Google's page also offers a free key; we have not settled whether a free key is enough for an assistant. See [Google, step by step](#google-step-by-step).
   - These routes have different requirements and limits. A paid chat subscription does not automatically pay for API calls.
4. Follow the supported browser sign-in or protected credential-entry flow. For API access, create the key in the provider's own account dashboard and enter it only in setup's designated secret field. **Do not paste keys, passwords or tokens into chat, workspace files, screenshots or shell commands.**
5. Setup tests your choice with a real request. If the test passes, setup saves the model. If it fails and you continue anyway, setup may leave no model configured; [Check your model](#check-your-model) shows how to set one.
6. Check the model's current price or subscription limits. For API access, enable billing as required and set spending limits and alerts. Check whether a budget is a hard stop or only a notification.
7. Finish setup without adding email, messaging apps or other optional connections.

## Google, step by step

The steps we walked are on [The short way on a Mac](/beginning/mac-short/#part-4-connect-it-to-google): create the key in Google AI Studio, run setup with the Google key named in the command, answer its questions, and choose the model. The key and setup steps come from OpenClaw's [Google page](https://docs.openclaw.ai/providers/google) and should be the same on other computers. We have tried them only on a Mac.

Two things to know before you start:

- **The access test may fail on a new key.** Ours reported "the provider is busy or limiting requests". We chose **Continue anyway** and then set the model ourselves.
- **Setting the model is then required.** After the failed test our setup had no model at all. This line fixed it:

  ```bash
  openclaw models set google/gemini-3.8-flash
  ```

## Check your model

Run:

```bash
openclaw models status
openclaw models fallbacks list
```

(Intel Mac local-prefix users: use the full command path shown on the [Intel Mac page](/beginning/intel-mac/#using-the-commands-in-the-rest-of-this-guide).)

The default should be the provider and model you selected. Leave [fallback](/entries/fallback/) models unconfigured for the first experiment, or include only ones whose costs and data handling you understand.

If no default is shown, list OpenClaw's models for your provider first. Replace `google` with `openai` or `anthropic` as needed:

```bash
openclaw models list --provider google
```

Then set one, using a name from that list:

```bash
openclaw models set google/gemini-3.8-flash
```

The list shows what OpenClaw knows of the provider's models. It does not prove that your account may use each one; the first reply does that.

A model name alone does not tell you which account is being billed. Check the selected connection and the provider's usage page too.

## First cloud checkpoint

In the chat, ask: "Reply with exactly: Cloud model ready." Confirm that you get a response, type `/status` to check the conversation's model, and look at the account's usage or quota display. A first answer can be slow: ours took more than 25 seconds and at most about six minutes.

A successful reply proves the connection works, not that the assistant can use file tools. You'll test that with invented notes in [Give it a first job](/beginning/first-job/). Do not begin with sensitive documents.

If setup reports an authentication, billing or model-access error, see [Troubleshooting](/beginning/troubleshooting/#authentication-billing-or-model-access-error).

For exact screens, use the current [OpenClaw OpenAI setup guide](https://docs.openclaw.ai/providers/openai/setup), [Anthropic setup guide](https://docs.openclaw.ai/providers/anthropic) or [Google setup guide](https://docs.openclaw.ai/providers/google). OpenAI's [authentication documentation](https://developers.openai.com/codex/auth) explains subscription versus API-key access.

---

**Next:** [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/).

**Related:** [Model](/entries/model/) · [The short way on a Mac](/beginning/mac-short/) · [Troubleshooting](/beginning/troubleshooting/)
