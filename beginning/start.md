---
layout: default
title: "Start the assistant safely"
permalink: /beginning/start/
description: "Limit what the assistant can run, check that OpenClaw keeps running in the background, and confirm which model answers."
---

*Part of [On Beginning](/entries/on-beginning/). Step 6 of 9.*

# Start the assistant safely

*For everyone who has finished setup, with a local or a cloud model.*

Setup has already started your assistant, and it may have left a chat open. This page sets a limit on what the assistant may run before you give it work, and checks that it keeps running.

**How this page was checked.** The commands were read against OpenClaw's documentation on December 27, 2026. We have not yet run the limit commands on the version we walked that day (2026.12.22).

## Know which account it runs in

The assistant can read and change files in the account it runs in. If you followed [The short way on a Mac](/beginning/mac-short/), it has an account of its own. It starts there with none of your documents, mail or saved passwords, and macOS keeps your account's private files from it. That does not cover shared folders, external disks, or anything you sign in to inside its account. If you installed it in your everyday account, it can reach what you can reach there. Give it practice files only until you have set the limits below and seen how it behaves.

## Limit what the assistant can run

For your first week, block the assistant from running Terminal commands on its own. Type these three lines in Terminal, pressing Return after each. If the chat is open in that window, open a second window first with Command-N.

```bash
openclaw config set tools.exec.mode deny
openclaw gateway restart
openclaw exec-policy show
```

The first line sets the limit. The second restarts the Gateway so the limit takes effect. The third prints the policy now in effect, which should be `deny`. We have not seen its output on the current version. If you cannot tell from what it prints that the policy in effect is `deny`, keep the output and give the assistant no real work yet.

This blocks the assistant from running shell commands on your computer. It does not by itself restrict file tools, web tools, or every plugin, and the documentation lists one more exception: separate coding programs that an assistant can be set up to start. Do not treat the workspace folder as a security boundary without checking the file-access settings. See [permission modes](https://docs.openclaw.ai/tools/permission-modes) for the other settings.

**About the word "full" in setup.** OpenClaw's quick setup records two things with that word. One is about how setup looks for AI apps and keys already on your computer. The other is a tool profile, which the documentation says "does not grant execution permissions". What the assistant may run is decided by the setting above, whichever setup choice you made.

## Check that it runs in the background

OpenClaw's core is a background program called the **[Gateway](/entries/gateway/)**. Setup normally installs it as a background service. Check:

```bash
openclaw gateway status
```

It should say the Gateway is running. The documentation's example shows it listening on port 18789.

- **If it is not installed,** run `openclaw gateway install`, then `openclaw gateway start`, which waits until the Gateway is ready.
- **If setup left the Gateway running inside a Terminal window** (you answered No to "Keep OpenClaw running in the background?"), press **Control-C** in that window to stop it, then run the two lines above.

## Confirm which model answers

1. Open the chat, in Terminal or in the browser. [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/) shows both.
2. If you have not yet had a reply from your assistant, send a short message and make sure you get one. Readers who came by the short Mac page already have.
3. Type `/status` in the chat. It shows the model this conversation is using. Local users should see their local model; cloud users should see their chosen cloud model.
4. Cloud users: look at your account's usage or quota page at the provider, as the [first cloud checkpoint](/beginning/cloud-model/#first-cloud-checkpoint) describes, so that you know which account is being metered.

Keep any login link for the browser page private. It works as a password for a short time.

---

**Next:** [Give it a first job](/beginning/first-job/).

**Related:** [Gateway](/entries/gateway/) · [Harness](/entries/harness/) · [Gateway commands](https://docs.openclaw.ai/cli/gateway) · [Troubleshooting](/beginning/troubleshooting/)
