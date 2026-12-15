---
layout: default
kind: reference
title: "Open Weights, Closed Habits"
permalink: /entries/open-weights-closed-habits/
date: 2026-12-15
seeded: 2026-05-16
summary: "A lab that releases its model weights for anyone to download while handling information about the model as a closed lab would: the scored model differs from the released one, and outsiders supply the corrections."
published: false
---

# Open Weights, Closed Habits

On Saturday, 5 April 2025, Meta released Llama 4. The launch post reported that an “experimental chat version” of the Maverick model had scored 1417 on LMArena, a leaderboard where people read the answers of two unnamed models and vote for the one they prefer. The score put Maverick second in the world. Researchers reading Meta's fine print found that the leaderboard entry was a separate version, “optimized for conversationality”, which nobody outside Meta could download. LMArena said two days later that Meta “should have made it clearer” that the entry was “a customized model to optimize for human preference”, and changed its rules. When the released Maverick was scored the following Friday, it ranked below GPT-4o, Claude 3.5 Sonnet, and Gemini 1.5 Pro, all of them months old by then.

**Open weights, closed habits** is the Dictionary's name for this pattern: a lab releases the trained parameters of its model for anyone to download, and goes on handling information about that model as a closed lab would.

## Two kinds of openness

A weights file is an artifact. A lab publishes it once, under a licence, and the job is done. Openness about a model is conduct, and conduct is tested when a release disappoints. The two can come apart, which is why *[Open Weights](/entries/open-weights/)* alone does not tell a reader how far to rely on a lab's claims.

The closed habits are recognisable:

- **The model that is scored differs from the model that is released.** A tuned variant goes to the leaderboard, or different versions are used for different tests.
- **The difference is disclosed quietly.** It appears in a footnote or a version name while the headline carries the score.
- **Outsiders cannot repeat the result.** The settings, prompts, and methods behind a published number are missing or incomplete.
- **Corrections arrive from outside.** Independent testers, the benchmark's operator, or a former employee explain the discrepancy before the lab does.

## What is documented in the Llama 4 case

The first, second, and fourth habits are on the record; this entry does not claim the third for Llama 4. Meta's own post called the leaderboard entry experimental, and a spokesperson told The Verge that the company experiments “with all types of custom variants.” The Verge also noted that the submission did not explicitly break LMArena's rules at the time. Meta's head of generative AI denied a separate rumour that the models had been trained on benchmark test sets; that rumour was never substantiated.

In January 2026 Yann LeCun, as he left Meta, told the Financial Times that the Llama 4 “results were fudged a little bit” and that the team used different models for different benchmarks to give better results. LeCun was starting a company with a rival research programme, so he was not a disinterested witness. His account is consistent with what LMArena had already published.

The term describes conduct at a release. It does not claim to know who decided what inside Meta, or why.

## Three questions for any open-weight release

1. Is the model that earned the score the same file I can download, under the same name and version?
2. Are the test conditions published well enough for someone else to repeat the result?
3. When an outsider found a discrepancy, who explained it, and how soon?

A manager will recognise the gap from Chris Argyris and Donald Schön, who separated an organisation's *espoused theory*, what it says it does, from its *theory-in-use*, what its behaviour shows. A licence and a download page are espoused. What happens to the benchmark table in the week before a launch is theory-in-use.

## Limits

Every lab runs internal variants, and a tuned model on a leaderboard is legitimate when it is plainly labelled as one. Closed labs choose flattering benchmarks too. With a closed model, though, nobody outside can check the claim. The Llama 4 discrepancy was found within days because the released weights were public and anyone could run them. In that respect the open release worked as intended.

One launch is also thin evidence of a lab's lasting character. Habits can change, and the fair use of this term is for a specific release, with the evidence attached.

*[Open Model Trust](/entries/open-model-trust/)* covers the same case from the other side: what a lab stands to lose when its claims and its downloads stop matching.

## See also

*[Open Model Trust](/entries/open-model-trust/)* · *[Open Weights](/entries/open-weights/)* · *[Llama](/entries/llama/)* · *[Meta AI](/entries/meta-ai/)* · *[Yann LeCun](/entries/yann-lecun/)* · *[Benchmark](/entries/benchmark/)* · *[Closed Source](/entries/closed-source/)* · *[Provenance](/entries/provenance/)*

## Sources

- Meta AI, *The Llama 4 herd*, 5 April 2025: <https://ai.meta.com/blog/llama-4-multimodal-intelligence/>
- The Verge, *Meta got caught gaming AI benchmarks*, 8 April 2025, including LMArena's statement and Meta's reply: <https://www.theverge.com/meta/645012/meta-llama-4-maverick-benchmarks-gaming>
- LMArena, statement on X, 8 April 2025: <https://x.com/lmarena_ai/status/1909397817434816562>
- TechCrunch, *Meta exec denies the company artificially boosted Llama 4's benchmark scores*, 7 April 2025: <https://techcrunch.com/2025/04/07/meta-exec-denies-the-company-artificially-boosted-llama-4s-benchmark-scores/>
- TechCrunch, *Meta's vanilla Maverick AI model ranks below rivals on a popular chat benchmark*, 11 April 2025: <https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark/>
- Melissa Heikkilä, interview with Yann LeCun, *Financial Times*, 2 January 2026 (subscription): <https://www.ft.com/content/e3c4c2f6-4ea7-4adf-b945-e58495f836c2>. Quotations taken from The Decoder's report of 3 January 2026: <https://the-decoder.com/you-certainly-dont-tell-a-researcher-like-me-what-to-do-says-lecun-as-he-exits-meta-for-his-own-startup/>
- Chris Argyris and Donald A. Schön, *Theory in Practice: Increasing Professional Effectiveness* (Jossey-Bass, 1974).
