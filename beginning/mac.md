---
layout: default
title: "Install OpenClaw on an Apple Silicon Mac"
permalink: /beginning/mac/
description: "Install OpenClaw on a Mac mini, MacBook, iMac or Mac Studio with an Apple M-series chip, or on Linux."
---

*Part of [On Beginning](/entries/on-beginning/). Step 3 of 9.*

# Install OpenClaw on an Apple Silicon Mac

*For a Mac mini, MacBook, iMac or Mac Studio with an Apple M-series chip. Linux users: see [On Linux](#on-linux) below.*

**Want a cloud model and the fewest decisions?** Use [The short way on a Mac](/beginning/mac-short/) instead of this page. It is one page from top to bottom, it puts the assistant in an account of its own, and it is the path we have walked ourselves.

**Check your Mac:** open **Apple menu → About This Mac**. If it says **Chip: Apple M…**, you're on the right page. If it says **Processor: Intel**, use [Install on an Intel Mac](/beginning/intel-mac/) instead.

**How this page was checked.** The commands and menu names were read against OpenClaw's documentation on December 27, 2026. We have not walked this page's installer on the current version. The installer we walked that day is the one on the short page.

## Before you install

- **Decide on cloud or local.** If you haven't yet, see [Choose your setup](/beginning/choose/).
- **Local model users:** first finish [Part 1 of Connect a local model](/beginning/local-model/#part-1-get-one-local-model-answering), so Ollama is installed and your model has answered once. Then come straight back here. OpenClaw's setup finds models that Ollama has loaded in the last few minutes.
- **Think about which account to install in.** The assistant can read and change files in the account it runs in. In a separate standard account, as on [the short page](/beginning/mac-short/#part-2-a-separate-account-for-the-assistant), it starts with none of your own files, and macOS keeps your account's private files from it, subject to macOS permissions and any access you grant. Shared folders, external disks and anything you sign in to inside that account are still within its reach.
- **On a Mac mini:** the steps are the same as on any other Mac. Do your first week with a display and keyboard attached. Running it unattended can come later.

## Install

1. Open **Terminal**: press **⌘-Space**, type "Terminal", and press Return. Terminal is a window where you type commands instead of clicking.
2. Paste this line and press Return:

   ```bash
   curl -fsSL --proto '=https' --tlsv1.2 https://openclaw.ai/install.sh | bash
   ```

3. Read the prompts as they appear. The installer checks what your Mac needs. If Node.js, a program OpenClaw depends on, is missing, the documentation says it installs it through Homebrew. We have not run this installer in a standard account; the one on [the short page](/beginning/mac-short/#part-3-install-openclaw) is the one we ran there.

If installation fails, stop and keep the exact error message. Don't keep repeating the installer. See [Troubleshooting](/beginning/troubleshooting/#installation-fails).

## Start setup

When installation finishes, setup (called *[onboarding](/entries/onboarding/)*) starts automatically.

1. **Answer setup's first menu.** Which menu you see depends on how setup was started.
   - The documentation says a new install offers **Quick start** or **Custom setup**. Quick start is enough for this guide. Custom setup also asks about telemetry, and whether setup may look for AI apps and keys already on your Mac.
   - When we started setup with a provider named in the command (as on the short page), we met a different menu, **Setup mode**, offering **QuickStart (recommended)**, **Manual setup**, and **Import from another agent**. We chose QuickStart.
   - Neither menu decides what the assistant may run on your Mac. You set that on [Start the assistant safely](/beginning/start/).
2. Choose your model connection. Follow **one** of these:
   - [Connect a local model (Ollama)](/beginning/local-model/#part-2-choose-ollama-during-openclaw-setup)
   - [Connect a cloud model (OpenAI, Anthropic or Google)](/beginning/cloud-model/)
3. Leave messaging apps, email and other add-ons unconfigured for now. In the setup we walked, the questions about channels and about extra skills each offered **Skip for now**.

Setup ends by opening a conversation with your assistant. The documentation says Quick start opens it in your browser; ours, started the other way, opened it inside Terminal. [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/) explains both.

## On Linux

*From the documentation; we have not walked it on Linux.*

Use the same install command in a terminal. When Node.js is missing, the documentation says the installer adds it from NodeSource, so expect to be asked for your administrator password. If you cannot give one, the documentation offers a second installer, `install-cli.sh`, that keeps everything under your home folder and, in the documentation's words, "needs no root access":

```bash
curl -fsSL --proto '=https' --tlsv1.2 https://openclaw.ai/install-cli.sh | bash
```

This installer does not start setup by itself. When it finishes, start setup with the command's full path:

```bash
"$HOME/.openclaw/bin/openclaw" onboard
```

Setup then follows [Start setup](#start-setup) above. The `openclaw` command lives in `~/.openclaw/bin`; the [Intel Mac page](/beginning/intel-mac/#using-the-commands-in-the-rest-of-this-guide) shows how to call it in the rest of this guide. If Git is missing, this installer adds it with your system's package manager, which can still ask for a password. For a local model, follow Ollama's Linux installation instructions; there is no Mac-style app to look for.

---

**Next:** [connect a local model](/beginning/local-model/#part-2-choose-ollama-during-openclaw-setup) or [connect a cloud model](/beginning/cloud-model/).

**Related:** [The short way on a Mac](/beginning/mac-short/) · [OpenClaw installation guide](https://docs.openclaw.ai/install) · [OpenClaw](/entries/openclaw/) · [Troubleshooting](/beginning/troubleshooting/)
