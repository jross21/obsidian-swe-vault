---
title: "Usability"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Usability

> [!abstract] In a nutshell
> Usability is a measure of how easy and pleasant a product is to use — how quickly and successfully people can get things done with it.

## What it is
Usability is a quality of a design, not a feature you bolt on. It asks a simple question: when a real person sits down to use this thing, can they actually accomplish what they came to do, without frustration? A highly usable interface feels obvious; a poor one makes people hesitate, make mistakes, or give up.

Experts (notably the Nielsen Norman Group) break usability into five dimensions: **learnability** (easy to figure out the first time), **efficiency** (fast once you know it), **memorability** (easy to come back to after a break), **errors** (few mistakes, and easy to recover from them), and **satisfaction** (pleasant to use).

Think of usability like the design of a door. A well-designed door tells you whether to push or pull just by its handle — you never think about it. A badly designed door makes you push when you should pull, again and again. Software has the same kinds of "doors" everywhere, and usability is about making them obvious.

> [!tip] Why it matters
> - Poor usability quietly drives users away — they leave rather than complain.
> - It directly affects real outcomes: task completion, fewer support tickets, higher satisfaction, and better conversion.
> - Spending even a small slice of a project's budget on usability tends to pay off many times over.
> - It is best baked into the design process from the start, not patched in at the end.

## Example
Imagine a checkout form that shows an error only after you hit "Submit," then clears everything you typed. Low usability: users make errors and can't easily recover. A usable version validates each field as you go, keeps your input, and explains exactly what to fix. Same task, far less frustration.

## Diagram
```mermaid
flowchart TD
  U[Usability] --> L[Learnability]
  U --> E[Efficiency]
  U --> M[Memorability]
  U --> R[Error recovery]
  U --> S[Satisfaction]
```

> [!warning] Common pitfalls
> - **Confusing usability with looks.** A beautiful interface can still be hard to use; usability is about ease, not polish.
> - **Testing only with the team.** The people who built it already know how it works; test with real, fresh users.
> - **Adding it at the end.** Usability needs to shape design decisions throughout, not after launch.
> - **Assuming more features means better.** Extra options can overwhelm and lower usability.

## Review
What is usability?::A measure of how easily and successfully people can accomplish their goals with a product. #flashcard
Name the five usability dimensions.::Learnability, efficiency, memorability, errors (recovery), and satisfaction. #flashcard
Why test usability with real users instead of the team?::The team already knows how it works, so they can't see where fresh users get stuck. #flashcard

## Related concepts
- [[Accessibility]] — usability for people with disabilities, a closely related goal
- [[Design]] — the broader practice usability guides
- [[Responsive Design]] — adapting layouts so they stay usable on any screen
- [[User Experience]] — the overall feeling of using a product, of which usability is a core part
- [[Semantic HTML]] — well-structured markup supports usable, accessible interfaces

> [!info]- Learn more
> - [Usability 101: Introduction to Usability – Nielsen Norman Group](https://www.nngroup.com/articles/usability-101-introduction-to-usability/)
> - [10 Usability Heuristics for User Interface Design – NN/G](https://www.nngroup.com/articles/ten-usability-heuristics/)
> - [Usability – Wikipedia](https://en.wikipedia.org/wiki/Usability)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
