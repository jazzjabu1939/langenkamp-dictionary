---
layout: default
title: "Testing a Setup Sheet"
description: "A case study: we wrote setup instructions from the documentation, then followed them for an hour on a spare Mac. Eleven places needed correcting."
permalink: /case-studies/testing-a-setup-sheet/
---

# Testing a Setup Sheet: One Hour, Eleven Corrections

*A case study from the making of [On Beginning](/entries/on-beginning/)*

Drafted by Matthew and Thea collaboratively  
Walk of December 27, 2026

## Opening

A student partner wanted to set up an AI assistant alone, on a MacBook Air with 8 GB of memory. We wrote a sheet of sixteen numbered steps that afternoon, working from OpenClaw's documentation and from an install we had done on another Mac a month earlier.

Then one of us sat down at a spare MacBook Air with the same chip and memory and followed the sheet as a student would. It took an hour. The setup worked. We compared the sheet with the screen at twelve places. It was right at one and wrong or silent at eleven. One mistake of our own also cost us the answer to the question we most wanted settled.

This case sets out what we expected, what we found, and what we changed.

## The question

We had read the documentation. We had installed the same software before. The sheet read well.

**Is that enough to hand a set of instructions to someone who will follow them alone?**

## How the walk was run

- **The computer:** a MacBook Air with an M2 chip and 8 GB of memory, on macOS 14.6.1.
- **The accounts:** a new standard account on the Mac, and a new, ordinary Google account opened for the test. We did not claim Google's student offer, which is for verified students.
- **The software:** the installer gave OpenClaw 2026.12.22. The sheet's Google steps had first been read from documentation installed on our own working computer, which was for an older version, and then checked against the current Google page on the web.
- **The people:** Matthew typed. Thea answered from another computer and could not see the test account's screen, so every reading came from text or screenshots that Matthew sent.

## What we expected

The first sheet made five predictions that the walk could test:

1. Google's site would take a new account straight to the page where a key is made.
2. Setup would ask for the key and then about four things: channels, optional extras such as web search, installing the background program, and a local model.
3. Setup would pick Google's largest model, and one step would change it to a smaller one.
4. Setup would end on a page in the browser.
5. Three more commands would be needed to start the assistant and open that page.

Four of the five were wrong. The second was partly right: setup asked more questions than it named, and in different words.

## What happened

The setup works. In the test account the assistant answered "ready" to the sheet's test line, through Google's `gemini-3.8-flash`. The line was sent twice and answered twice.

The first answer took more than 25 seconds and at most about six minutes. Nobody was watching the screen when it arrived.

## Twelve places compared, eleven wrong or silent

**Google's pages**

1. **The welcome page.** A new account lands on a page headed "Welcome to Google AI Studio" with one button, **Get started**. The sheet went straight to the key page.
2. **The key box.** The box is headed "Create a new key", with a name and a project already filled in. The button is **Create key**. The sheet named none of this.

**Setup's questions**

3. **Setup mode.** The first question offers QuickStart, Manual setup, or Import from another agent. The sheet did not mention it.
4. **The access test.** Setup asks "Test AI access now with a live completion?" We said yes and it failed: "the provider is busy or limiting requests". It then offers **Fix model/auth setup** or **Continue anyway**. The sheet mentioned neither.
5. **Channels.** "Select channel": Skip for now. This one matched the sheet.
6. **Memory.** "Set up memory embeddings?" was not on the sheet.
7. **Web search.** A list of about ten search services, with one already selected. The sheet said only "skip, or take what it suggests".
8. **Skills.** "Install missing skill dependencies", a checklist of about twenty tools with **Skip for now** ticked. The sheet did not name it.

**After setup**

9. **How setup ends.** Setup ends in a chat inside Terminal, with the assistant named Molty. The sheet expected a page in the browser.
10. **The model.** The sheet said setup would pick Google's largest model. After the failed test, setup had saved no model at all: "No model is configured". The step that sets the model was therefore required. It worked.
11. **The background program.** Setup had already installed and started it. The sheet's three commands were not needed.
12. **The wait.** The sheet did not say how long an answer may take. The first one took well over 25 seconds.

Eleven of the twelve were things the sheet got wrong or left out. Most were small. In our judgment any one of them could stop a person working alone, who cannot tell a harmless difference from a sign that something has broken.

## The crash that belonged to one computer

On the test Mac, Safari closed itself every time a password form was submitted. That blocked the Google sign-in completely.

The Mac had a new Safari (26.5) on an old macOS. The crash report showed Safari failing at the moment it goes to offer to save the password. Switching off Safari's AutoFill for user names and passwords cleared it. A Mac on current macOS should not show it.

A test machine brings its own faults, and they have to be told apart from faults in the instructions. The crash report settled this one.

## The finding we lost

The question we most wanted answered was about cost: **is Google's free key enough to run an assistant?**

The first test message sat on the screen with no answer. Half a minute passed. It looked like a failure, and the earlier access test had already failed. Matthew went to Google's site and switched on billing for the test account. That took about four minutes. When he came back, "ready" was on the screen.

We cannot say whether the free key was enough or whether the answer came only once billing was on. Both readings fit what we saw.

We tried to recover the finding with a second key. In that Google account the new key was attached to the same billing, so the attempt settled nothing.

Two things went wrong together. The sheet had not said how long to wait, so a slow answer looked like a failed one. And we changed a second thing while the first was still in doubt.

## What we changed

**In the sheet**, the second draft:

- has a section on cost, which says plainly that the free key is unconfirmed and that a chat subscription or student offer is separate from the meter on a key;
- names Google's welcome page and the key box;
- lists setup's questions in the order we met them, with the answer we gave to each;
- says that setup ends in a chat inside Terminal, and that "No model is configured" is expected there;
- makes the model step required, and drops the commands that were not needed;
- says how long the first answer may take;
- states at the top which steps were walked, on what computer, and on what date.

**In this guide**, the walk became [The short way on a Mac](/beginning/mac-short/), where each step says **Walked** or **Not walked**. It also showed that people finish setup looking at a kind of window many have never used, which is why [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/) exists.

## Still not settled

- Whether a free Google key is enough.
- Whether the assistant comes back by itself after the Mac account is logged out and in again. We did not do the restart test.
- Whether web search works on a free key.
- The first five steps of the sheet, which prepare the Mac. They were not walked: the test Mac had nothing to tidy, already had Apple's developer tools, and was left on its old macOS.

## Questions for discussion

1. Sort the twelve differences into two piles: those a careful second reading of the documentation could have caught, and those only a walk could find. What does the second pile have in common?
2. Part of the documentation we first read was for an older version than the one a student would install. How would you find out which version your instructions describe?
3. Billing was switched on while a request was still waiting. Write the two-line rule that would have saved the finding. Who should hold that rule during a test: the person at the keyboard or the person watching?
4. The person typing and the person answering could not see the same screen. What did that cost? What did it force them to do that turned out to be useful?
5. Compare two labels on a set of instructions: "Tested" and "Steps 5 to 12 walked on a MacBook Air, M2, 8 GB, on December 27, 2026". What can a reader do with the second that they cannot do with the first?
6. Take a set of instructions you rely on at work or in a course. Which steps do you know someone has walked? How do you know?

---

**Related:** [On Beginning](/entries/on-beginning/) · [The short way on a Mac](/beginning/mac-short/) · [Two ways to talk to your assistant](/beginning/talking-to-your-assistant/) · [For Students](/for-students/)
