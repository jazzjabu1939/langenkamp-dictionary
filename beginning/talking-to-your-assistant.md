---
layout: default
title: "Two ways to talk to your assistant"
permalink: /beginning/talking-to-your-assistant/
description: "After setup: what the chat inside Terminal is, how to open OpenClaw's page in your browser, and when to use which."
---

*Part of [On Beginning](/entries/on-beginning/). Step 5 of 9.*

# Two ways to talk to your assistant

*For anyone who has finished setup. You do not need to have used Terminal before.*

Setup ends by opening a conversation with your assistant. OpenClaw gives you two places to hold that conversation: a chat inside Terminal, and a page in your web browser. Both reach the same assistant and show the same conversations.

Give the assistant no real work yet. The next page, [Start the assistant safely](/beginning/start/), sets a limit on what it may run.

**How this page was checked.** The chat inside Terminal is described from our own setup on December 27, 2026 (OpenClaw 2026.12.22 on a MacBook Air) and from OpenClaw's [TUI page](https://docs.openclaw.ai/web/tui). The page in the browser is described from the documentation only: we did not open it during that setup. Key names and commands are the ones in the documentation on that date.

## The chat inside Terminal

Terminal is a window where you type instead of clicking. The chat that setup leaves you in runs inside that window. OpenClaw calls it the **TUI**, short for terminal user interface.

### What is on the screen

From top to bottom:

- **The top line** shows the address of your assistant on this computer, the assistant's name, and the name of the conversation. Ours read `openclaw tui - ws://127.0.0.1:18789 - agent main (Molty) - session dashboard:welcome`. Molty is the name OpenClaw gives a new assistant until you choose one.
- **The middle** holds your messages and the assistant's replies.
- **The status line** says what is happening: connecting, running, working, idle, or error. Ours read "connected" and "idle" while the assistant waited for us, and "running" with a count of seconds while it worked.
- **The line under it** names the model and counts tokens, the units a model measures text in. Ours showed `gemini-3.8-flash` and `tokens 13k/1.0m (1%)`. We read that as 13 thousand used out of about a million the model can hold in one conversation.
- **The last line** is where you type.

### Type and send

- Type your message and press **Return**. (OpenClaw's documentation calls this key Enter.)
- For a new line inside a message, press **Shift-Return** or **Control-J**.
- To stop the assistant in the middle of an answer, press **Esc**.
- Type `/help` and press Return to list the commands the chat understands. `/status` shows the conversation and the model in use.

The shortcuts on this page use the **Control** key, even on a Mac. The documentation writes it as Ctrl.

A first answer can be slow. Ours took more than 25 seconds and at most about six minutes. While the status line says "running", the assistant is still at work.

### Start a new conversation

Type `/new` and press Return. The documentation says OpenClaw archives the conversation you were in and starts a fresh one. We have not checked where an archived conversation appears afterwards, so until you have, stay in one conversation if you may want it again.

**Control-P** opens a list of your recent conversations: up to 50, from the last seven days.

A new conversation does not start with the old messages in front of the model. [Memory and continuity](/beginning/memory/) explains what carries over.

### Leave the chat

Type `/exit` and press Return, or press **Control-D**. Pressing **Control-C** once clears what you have typed; pressing it twice leaves the chat.

Leaving the chat does not stop your assistant. Its background program, the [Gateway](/entries/gateway/), keeps running. [Stop, back up and recover](/beginning/recovery/) shows how to stop it.

### Open it again

Open Terminal: press **Command-Space**, type Terminal, press Return. Then type:

```bash
openclaw tui
```

The chat opens on the conversation you used last.

## The page in your browser

*From the documentation; we have not opened it on the version we walked.*

OpenClaw also has a page that opens in your web browser, with the chat, the list of conversations, and the settings. The documentation calls it the **[dashboard](/entries/dashboard/)** or **Control UI**. It is served by your own computer, at `http://127.0.0.1:18789/`. That address means "this computer", so the page is not on the public internet.

### Open it

In Terminal, type:

```bash
openclaw dashboard
```

If the chat is open in that Terminal window, open a second window first with **Command-N**.

The command opens your browser and signs that browser in. The documentation says the browser then stays signed in, so later you can run the command again or go to the address above.

- The sign-in link works once and expires after ten minutes. Treat it like a password: keep it out of messages and screenshots.
- The page controls your assistant and its settings. Do not make it reachable from other computers.
- It needs a recent browser: Safari 26.2 or later on macOS 26.2 or later, or a Chrome or Firefox released in the last six months. If your browser is too old, OpenClaw says so and tries another browser installed on your computer. If none will do, use the chat inside Terminal.

### Find your way around

- **Sessions**, in the bar at the side, lists your conversations. **New session**, marked **+**, starts a new one.
- Type in the box at the bottom of the chat and press **Return** to send. **Shift-Return** adds a new line. That is the setting the page starts with; it can be changed.
- **Settings** holds the model, the appearance, and the rest.

## Same assistant, same conversations

Both the chat inside Terminal and the page in the browser connect to the Gateway on your computer. OpenClaw's documentation says the Gateway stores every conversation, "so every client shows the same ones". Our own setup showed one sign of this: the chat inside Terminal opened on a conversation named `dashboard:welcome`.

The two do not always open on the same conversation. To find one you started in Terminal, open **Sessions** in the browser and choose it from the list. To go the other way, the documentation gives two routes: in the browser, the menu at the top of a conversation has **Continue in terminal…**, which shows a command to run; in Terminal, `openclaw resume` lists recent conversations to open. We have not tried any of the three.

## When to use which

**The chat inside Terminal** is already open when setup ends. It suits a quick question, and it works on a computer whose browser is too old for the page.

**The page in the browser** suits longer work: reading a long reply, finding an older conversation, changing settings, and answering the assistant when it asks permission to run something.

Neither is the more correct one. Use whichever you find easier to read.

## If it doesn't open

- **Terminal says `command not found: openclaw`.** Open a new Terminal window and try again. If it still fails, see [Troubleshooting](/beginning/troubleshooting/#command-not-found-openclaw).
- **`openclaw tui` stops and says no Gateway is running, or the chat says "disconnected".** Check the background program:

  ```bash
  openclaw gateway status
  ```

  If it is installed but stopped, run `openclaw gateway start`, which waits until it is ready. If it says no service is installed, run `openclaw gateway install` and then `openclaw gateway start`.
- **The chat says "No model is configured".** Setup did not save a model. Run `openclaw models set` followed by the model's name, for example `openclaw models set google/gemini-3.8-flash`. This happened to us after setup's access test failed.
- **You sent a message and nothing came back.** Wait a few minutes the first time. Then type `/status` in the chat. In a second Terminal window, `openclaw models status` shows whether the model and its account are in order.
- **`openclaw dashboard` asks to install a service.** The page needs the Gateway running. Accept, or run the two Gateway commands above.
- **The browser shows an update screen.** The browser is too old for the page. Update it, or use the chat inside Terminal.
- **The page asks for a "Gateway secret", or says the link expired.** Run `openclaw dashboard` again. It makes a fresh link and signs the browser in.
- **It worked yesterday and not today.** On a Mac the Gateway runs as part of the account it was installed in. Log in to that account, then check `openclaw gateway status`. We have not yet walked a restart on the current version.

---

**Next:** [Start the assistant safely](/beginning/start/).

**Related:** [Dashboard](/entries/dashboard/) · [Gateway](/entries/gateway/) · [OpenClaw's TUI page](https://docs.openclaw.ai/web/tui) · [OpenClaw's dashboard page](https://docs.openclaw.ai/web/dashboard) · [Troubleshooting](/beginning/troubleshooting/)
