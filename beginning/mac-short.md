---
layout: default
title: "The short way on a Mac"
permalink: /beginning/mac-short/
description: "One page, top to bottom, for a Mac with an Apple chip: a separate account, OpenClaw, a Google key, and a first answer."
---

*Part of [On Beginning](/entries/on-beginning/). Steps 3 and 4 of 9, on one page.*

# The short way on a Mac

*For a Mac with an Apple chip (M1 or later) and a cloud model. Follow it from top to bottom. If [Choose your setup](/beginning/choose/) sent you here, you are in the right place.*

You will make a separate account on your Mac for the assistant, install OpenClaw in it, connect it to one of Google's Gemini models, and get a first answer. Allow 60 to 90 minutes, with the Mac on its charger.

**How this page was checked.** We walked steps 5 to 12 on December 27, 2026, on a MacBook Air with an M2 chip and 8 GB of memory, running macOS 14.6.1. Steps 6 and 11 were walked in part, and say which part. The installer gave OpenClaw 2026.12.22. Each step below says **Walked** or **Not walked**. A step we did not walk comes from OpenClaw's or Apple's documentation, or from an earlier install of ours. If a step behaves differently from what is written, stop there and keep the exact words on the screen.

## What you are building

An AI assistant has two parts. The **[model](/entries/model/)** does the thinking. Here it is Google's Gemini, running on Google's computers. The **[harness](/entries/harness/)** is the program on your Mac that gives the model tools, files and memory. Here it is [OpenClaw](/entries/openclaw/). If setup offers a local model, Ollama or LM Studio, say no; this page does not use one.

## Before you start

- Have the password of an administrator of this Mac, a Google account you can sign in to, and a pen and paper. On your own Mac the administrator is usually you. On a Mac managed by a school or an employer you may not have that password; ask before you go on.
- Part 2 logs you out, which closes this page. Write down its address now, or open it on your phone: `langenkamp.io/beginning/mac-short/`.
- A key or a password never goes into a text, an email or a chat.
- Everything you later send the assistant goes to Google. Keep material that must stay on your Mac out of the assistant's account.

## What it costs

The key your assistant uses has its own meter at Google. A Google subscription or student offer for the Gemini chat product is a separate thing. Do not assume it pays for the key.

Google's page offers a free key. **We have not settled whether a free key is enough.** In our test, billing was switched on for the Google account while the first request was still waiting, and the answer arrived during those minutes. We cannot say which one produced it.

OpenClaw's documentation says its default Google model, `google/gemini-4-carbon`, requires a paid project. Step 11 sets a different one, `google/gemini-3.8-flash`.

If a page asks for billing, or the test in step 12 fails with a message about quota or billing, stop and decide deliberately. If you are doing this for a class, ask your instructor before you add a payment card.

## Using Terminal

Several steps ask you to type a line in Terminal, a window where you type commands instead of clicking. To open it, press Command-Space, type Terminal, and press Return. Copy a line from this page, paste it into the Terminal window with Command-V, and press Return to run it. Wait until Terminal shows an empty line you can type on again before you enter the next one.

## Part 1. Prepare the Mac (in your own account)

**1. Stop any earlier try.** *Not walked.* If you have installed Ollama, click its icon in the menu bar at the top of the screen and choose Quit. If you have installed OpenClaw before, type these two lines in Terminal, pressing Return after each:

```bash
openclaw gateway stop
openclaw gateway uninstall
```

*You should see:* a line saying the service stopped or was removed.

*If Terminal says "command not found":* Terminal could not find the program, which is not proof that none is installed. If you have never installed OpenClaw, go on. If you have, try the same two lines with the full path in front, `"$HOME/.openclaw/bin/openclaw" gateway stop` and then `"$HOME/.openclaw/bin/openclaw" gateway uninstall`. If that also fails, stop here and keep the message.

*Why:* two copies of the assistant on one Mac compete for the same connection. The documentation says uninstalling the service keeps your settings and files.

**2. Update your Mac.** *Not walked.* **Apple menu → System Settings → General → Software Update.** Install what is offered.

*Why:* our test Mac had a new Safari on an old macOS, and Safari closed itself each time a password form was submitted. See [the note under step 9](#if-safari-closes-itself).

**3. Check that your disk is protected.** *Not walked.* **System Settings → Privacy & Security → FileVault.** If FileVault is off, consider turning it on, and keep the recovery key somewhere safe.

**4. Install Apple's developer tools.** *Not walked; they were already on our Mac.* In Terminal type:

```bash
xcode-select --install
```

Click Install, then Agree, and wait for it to finish. If it says the tools are already installed, go on.

*You should see:* typing `xcode-select -p` prints a folder path.

## Part 2. A separate account for the assistant

**5. Make the account.** *Walked.* **System Settings → Users & Groups → Add User.** Type the administrator's password when asked. Choose the type **Standard**. Give the account your assistant's name and a new password, and write the password down.

*You should see:* the new account listed in Users & Groups, marked "Standard".

*Why:* the assistant can read and change files in the account it runs in. In an account of its own it starts with none of your documents, mail or saved passwords. macOS keeps one account's private files from another. That does not cover shared folders, external disks, or anything you sign in to inside the assistant's account.

**6. Log in to the new account.** *Walked in part.* **Apple menu → Log Out**, then log in as the assistant. When the Mac offers an Apple Account, choose "Set Up Later", and skip the other offers. On our walk we switched users without logging out, so we did not see the Log Out path or those offers that day; they come from our earlier install.

*You should see:* a new, empty desktop. Everything from here to the end happens in this account. Open Safari, go to `langenkamp.io/beginning/mac-short/`, and carry on at Part 3.

## Part 3. Install OpenClaw

**7. Run the installer.** *Walked.* Open Terminal and paste this line, then press Return. It installs OpenClaw inside this account only. It asked us for no administrator password.

```bash
curl -fsSL --proto '=https' --tlsv1.2 https://openclaw.ai/install-cli.sh | bash -s -- --no-onboard
```
{: .wrap-command}

<style>.main-content .wrap-command pre, .main-content .wrap-command pre > code { white-space: pre-wrap; overflow-wrap: anywhere; }</style>

It is one long line, though the page may show it on two. Copy all of it.

**8. Tell Terminal where to find it.** *Walked.* Paste this line and press Return. Then close Terminal and open a new Terminal window.

```bash
echo 'export PATH="$HOME/.openclaw/bin:$PATH"' >> ~/.zshrc
```

*You should see:* in the new window, typing `openclaw --version` prints a version number. Ours was 2026.12.22. Write yours down.

## Part 4. Connect it to Google

**9. Create your Google key.** *Walked.* In Safari, go to `aistudio.google.com/apikey` and sign in with your Google account.

- If a page headed "Welcome to Google AI Studio" appears, click **Get started** and accept Google's terms. Then type `aistudio.google.com/apikey` in the address bar again.
- Click the button to create an API key. A box headed "Create a new key" opens, with a name and a project already filled in. Leave both as they are and click **Create key**.
- Copy the key with the copy button.

*You should see:* a long string of letters and numbers. Treat it like a password. Leave the page open until step 10 has taken the key.

<a id="if-safari-closes-itself"></a>*If Safari closes itself when you sign in:* this happened to us with Safari 26.5 on macOS 14.6.1. Unticking **Safari → Settings → AutoFill → User names and passwords** cleared it. A Mac on current macOS should not show it.

**10. Run the setup.** *Walked.* In Terminal type:

```bash
openclaw onboard --auth-choice gemini-api-key
```

Setup opens with a notice about risk. An assistant with tools is powerful, and accepting that notice is your decision. Then it asks a series of questions. Move with the arrow keys and confirm with Return. These are the ones we met, roughly in this order:

- **Setup mode:** choose **QuickStart (recommended)**. It is already selected. The other choices were Manual setup and Import from another agent.
- **The key:** paste it when asked.
- **"Test AI access now with a live completion?":** Yes. Ours failed with "the provider is busy or limiting requests". Setup then offered **Fix model/auth setup** or **Continue anyway**. We chose **Continue anyway**, and step 11 dealt with it.
- **Select channel** (Telegram, WhatsApp and so on): **Skip for now**.
- **"Set up memory embeddings?":** No.
- **Web search** (a list of about ten services): if the list offers a way to skip, take it. This guide's advice is to leave web search off for your first week. If you see no way to skip, keep **Gemini (Google Search)**, which is already selected. That is what we did; we did not read to the end of the list, so we cannot tell you whether a skip is there. Kept, it lets the assistant search the web through Google with the key you just entered.
- **"Install missing skill dependencies"** (a checklist of about twenty tools): leave **Skip for now** ticked and press Return.
- **A local model, Ollama or LM Studio,** if offered: No.
- **Any question not on this list:** keep the choice that is already selected and write the question down. If it asks about billing, payment, or connecting another account or app, stop instead.

*You should see:* setup ends in a chat inside the Terminal window. Its first line begins `openclaw tui`, and the assistant is called Molty until you give it a name. Ours said "No model is configured" and "welcome failed". After a failed access test that is expected.

From here on there are two kinds of Terminal window. In the chat, what you type goes to the assistant as a message. In an ordinary Terminal window, what you type is a command. Step 11 needs an ordinary one.

**11. Choose the model.** *The second command was walked; the first is from the documentation.* Leave the chat window as it is. Open a second Terminal window with Command-N. Type this line first and press Return:

```bash
openclaw models list --provider google
```

*You should see:* OpenClaw's list of Google models, with names beginning with `google/`. Look for `google/gemini-3.8-flash`. If it is not there, stop and keep what the command printed.

If it is there, type this line and press Return:

```bash
openclaw models set google/gemini-3.8-flash
```

*You should see:* the line at the bottom of the chat window now shows `gemini-3.8-flash`.

## Part 5. Test it and finish

**12. The test.** *Walked.* In the chat window type this and press Return:

> Reply with the single word: ready.

*You should see:* the assistant answers "ready". Our first answer took more than 25 seconds and at most about six minutes; nobody was watching when it arrived. Give it six minutes before deciding it has failed. The model, the key and the harness are then connected.

*If nothing has come back after that:* see "You sent a message and nothing came back" under [If it doesn't open](/beginning/talking-to-your-assistant/#if-it-doesnt-open), and keep what the commands there print.

*If it answers with an error about quota or billing:* stop, and read [What it costs](#what-it-costs) again before adding a card.

**13. Sign out of Google.** *Not walked.* In Safari, on the Google page, click your picture at the top right and choose **Sign out**.

*Why:* the key keeps working without it, and your Google mail is then no longer signed in inside the assistant's account.

**14. Restart test.** *Not walked.* Log out of the assistant's account and log back in. Open Terminal and type:

```bash
openclaw gateway status
```

*You should see:* it reports that the Gateway is running. To open the chat again, type `openclaw tui`. If it is not running, see [If it doesn't open](/beginning/talking-to-your-assistant/#if-it-doesnt-open).

The documentation says the Gateway starts again each time this account logs in, so expect the assistant to work only while the account is logged in. We have not tested what happens when the Mac sleeps.

## What comes next

You are looking at a chat inside Terminal, and your assistant has no limits set yet. Do these two pages before you give it real work:

1. [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/): what that Terminal chat is, how to leave it and open it again, and how to open the page in your browser.
2. [Start the assistant safely](/beginning/start/): stop the assistant from running commands on its own.

Then go on to [Give it a first job](/beginning/first-job/).

## Rules of the road

- **Your key and passwords stay with you.**
- **What you send the assistant goes to Google.**
- **Check the assistant's work.** It reports "done" when it believes it is done. Look for yourself.
- **Stop when a step does not give the expected result,** and keep the exact words on the screen.

---

**Next:** [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/).

**Related:** [Connect a cloud model](/beginning/cloud-model/) · [A case study: testing a setup sheet](/case-studies/testing-a-setup-sheet/) · [OpenClaw's Google page](https://docs.openclaw.ai/providers/google) · [Troubleshooting](/beginning/troubleshooting/)
