---
layout: default
kind: glossary
title: "World Model"
permalink: /entries/world-model/
date: 2026-12-17
seeded: 2026-05-16
first_published: 2026-12-17
last_revised: 2026-12-17
summary: "A system's internal representation of how some part of the world behaves, used to predict what happens next and what its own actions will cause; in AI the term now names a training simulator, a proposed architecture, and a kind of product."
published: true
---

# World Model

A **world model** is a system's internal representation of how some part of the world behaves, good enough to predict what will happen next and, above all, what will happen if the system acts. A chess player who sees that a move loses the queen three turns later is using one. So is a driver who brakes when a ball rolls into the street, expecting a child behind it.

The idea is older than the computer. In *The Nature of Explanation* (1943) the Cambridge psychologist Kenneth Craik proposed that thinking works this way: “If the organism carries a ‘small-scale model’ of external reality and of its own possible actions within its head, it is able to try out various alternatives, conclude which is the best of them, react to future situations before they arise.” A mistake made inside the model costs nothing.

In AI the term now covers three things, and a reader should ask which one is meant.

1. **A learned simulator for training an agent.** In [*World Models*](https://arxiv.org/abs/1803.10122) (2018), David Ha and Jürgen Schmidhuber trained a neural network to predict a game environment, trained an agent “entirely inside of its own hallucinated dream,” and then moved the agent back into the real game.
2. **A proposed architecture for machine intelligence.** *[Yann LeCun](/entries/yann-lecun/)* argues that a system trained only on language lacks a model of the physical world and that human-level AI will need one. His proposal, JEPA, predicts an abstract description of what comes next and leaves out detail that cannot be predicted.
3. **A product that generates a world to explore.** *[Google DeepMind](/entries/google-deepmind/)* calls its Genie systems world models. [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) (August 2025) turned a text prompt into a scene that a user could walk through in real time and that stayed consistent for a few minutes. DeepMind's definition is “AI systems that can use their understanding of the world to simulate aspects of it, enabling agents to predict both how an environment will evolve and how their actions will affect it.”

Whether a language model has a world model is an open research question, with evidence on both sides. In [one experiment](https://arxiv.org/abs/2210.13382) a GPT-style network was trained only on lists of Othello moves. It formed an internal representation of the board, and when the researchers altered that representation, its moves changed to match. In [another](https://arxiv.org/abs/2406.03689), networks trained on taxi routes through New York City gave turn-by-turn directions with near-perfect accuracy. When the researchers closed 1 percent of the streets, accuracy fell to 67 percent, and the street map they reconstructed from the model was full of streets that do not exist. The model could follow familiar routes and had no reliable map.

The Dictionary takes one working lesson from the taxi study, and the lesson is ours, since the authors were measuring models and gave no advice to operators. Good results on the usual cases do not show that a system has the map. Change the conditions and look again. Before trusting an *[agent](/entries/agent/)* with work where a wrong prediction is expensive, give it a closed street: a case off its familiar route, with an answer you already know.

A caution on the word itself. *World* is generous. Every world model built so far covers a board, a game, a street grid, or a few minutes of video. When a company says its system has a world model, the useful questions are which world, and how the claim was tested.

*[William Gibson](/entries/william-gibson/)* supplies the cautionary case. In *[The Peripheral](/entries/the-peripheral/)* (2014) and *Agency* (2020), people in twenty-second-century London use a mysterious server to send messages into the past. The first message splits off a new timeline, and the hobbyists who open these timelines call each one a *stub*. A stub is a real world with real people in it, and Gibson is clear that it is no simulation. Its makers nevertheless use it as Craik's small-scale model: a place to try things out, where the consequences fall on someone else. One character explains the name: “Imperialism. We're third-worlding alternate continua. Calling them stubs makes that a bit easier.” In *Agency* the police inspector Lowbeer asks that they be called branches, a correction the Dictionary takes up under *[Naming](/entries/naming/)*. Setting stubs beside world models is the Dictionary's comparison. Gibson's stubs are branches of history, and a world model is software. The comparison is kept for the question it raises about the third sense above, the generated world. Craik's bargain, that a mistake inside the model costs nothing, holds only while nobody lives in the model.

## See also

- *[Yann LeCun](/entries/yann-lecun/)*
- *[Model](/entries/model/)*
- *[Reality Contact](/entries/reality-contact/)*
- *[Verification Gap](/entries/verification-gap/)*
- *[Big Blob of Compute](/entries/big-blob-of-compute/)*
- *[Maps Are Not Weather](/entries/maps-are-not-weather/)*
- *[The Peripheral](/entries/the-peripheral/)*
- *[Naming](/entries/naming/)*

## Sources

- Kenneth Craik, *The Nature of Explanation* (Cambridge University Press, 1943), chapter 5. The quotation was checked against two published transcriptions, not against the book.
- David Ha and Jürgen Schmidhuber, [*World Models*](https://arxiv.org/abs/1803.10122), 2018.
- Yann LeCun, [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf), 2022.
- Google DeepMind, [“Genie 3: A new frontier for world models”](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/), 5 August 2025.
- Kenneth Li and others, [“Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task”](https://arxiv.org/abs/2210.13382), ICLR 2023.
- William Gibson, *The Peripheral* (G. P. Putnam's Sons, 2014) and *Agency* (Berkley, 2020). The “Imperialism” line is Ash's, in *The Peripheral*; it was checked against the passage as quoted in the [*SFRA Review*](https://sfrareview.org/2022/07/20/same-as-it-ever-was-portrayals-of-appalachia-in-william-gibsons-the-peripheral/) and one other transcription, not against the book. Gibson describes how a stub is made in [“One Tough Zeitgeist”](https://locusmag.com/feature/william-gibson-one-tough-zeitgeist/), *Locus*.
- Keyon Vafa and others, [“Evaluating the World Model Implicit in a Generative Model”](https://arxiv.org/abs/2406.03689), NeurIPS 2024; the 67 percent figure is Vafa's, quoted in [MIT News](https://news.mit.edu/2024/generative-ai-lacks-coherent-world-understanding-1105), 5 November 2024.
