---
title: "User story"
aliases: []
tags: ["sdlc/concept", "type/practice"]
category: "SDLC & Practices"
sub-category: "Concept"
status: new
level: intermediate
---

# User story

> [!abstract] In a nutshell
> A short, user-focused description of a feature, usually phrased as "As a user, I want...".

## What it is
A user story is a tiny description of a feature written from the point of view of the person who'll use it. Instead of a dry technical spec like "implement password reset endpoint," a user story says what the *user* wants and why: "As a user, I want to reset my password so I can get back into my account when I forget it."

The classic template is: **As a [type of user], I want [some goal] so that [some benefit].** That little structure keeps the focus on real human value rather than on the code mechanics. It reminds the team that they're not just building features — they're solving problems for people.

Think of telling a tailor "I want a jacket with deep inside pockets so I can carry my passport safely when I travel." You've described what you need and why, but you've left the *how* to the expert. A user story does the same: it states the user's need and lets the developers figure out the implementation.

> [!tip] Why it matters
> - It keeps work tied to real user value, not just a checklist of technical tasks.
> - The "so that" clause forces everyone to ask *why* a feature is worth building.
> - Stories are small and concrete, which makes them easy to prioritize in a [[Backlog]] and pull into a [[Sprint]].
> - They spark conversation: a story is a starting point for the team to discuss details, not a complete [[Requirements]] document.

## Example
A well-formed user story:

> As a returning customer, I want to save my shipping address so that I don't have to re-type it every time I check out.

From this, the team knows who benefits, what they want, and why it matters — and can break it into the concrete coding tasks needed to deliver it.

> [!warning] Common pitfalls
> - Writing them from the *system's* point of view ("As the database, I want...") — they should center a real user.
> - Dropping the "so that" benefit, which loses the *why* and makes prioritizing harder.
> - Making a story so huge it can't fit in one [[Sprint]] (these oversized ones are often called "epics" and need splitting).
> - Treating a user story as a full spec; it's a conversation starter, not the complete set of [[Requirements]].

## Review
What is the classic user story template?::"As a [type of user], I want [some goal] so that [some benefit]." #flashcard
Why does the "so that" clause matter in a user story?::It captures the *why* — the real user value — which keeps work tied to benefit and makes prioritizing easier. #flashcard
Is a user story a complete requirements spec?::No; it is a conversation starter that states a user's need, leaving the implementation details for the team to discuss. #flashcard

> [!info]- Learn more
> - [User Stories With Examples and a Template (Atlassian)](https://www.atlassian.com/agile/project-management/user-stories)
> - [User Story Template (Agile Alliance)](https://agilealliance.org/glossary/user-story-template/)
> - [Why the Three-Part User Story Template Works So Well (Mountain Goat Software)](https://www.mountaingoatsoftware.com/blog/why-the-three-part-user-story-template-works-so-well)

## Related concepts
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Backlog]] — The prioritized list of everything that might be built.
- [[Requirements]] — A clear statement of what software must do and constraints it must meet.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
