---
title: "Design"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Design

> [!abstract] In a nutshell
> In frontend work, design is the deliberate shaping of how an interface looks and behaves so it is clear, consistent, and pleasant to use.

## What it is
Design is the craft of deciding how a product presents itself to people — its layout, colors, typography, spacing, and the flow of how someone moves through it. It is not just decoration; good design organizes information so users instantly understand what they're looking at and what to do next.

Designers lean on visual principles like **hierarchy** (what to notice first), **contrast** (making important things stand out), **proximity** (grouping related items), **balance** (distributing elements so the page feels stable), and **consistency** (similar things look and behave the same way). Applied well, these aren't just aesthetic — they make a product easier to use.

Think of design like the layout of a well-run grocery store. Signs guide you, related products sit together, and the busiest items are easy to reach. You barely notice the planning, but it's the reason you can shop quickly. A badly designed store leaves you wandering — and a badly designed interface does the same.

> [!tip] Why it matters
> - Clear design improves [[Usability]], helping people complete tasks faster and with fewer mistakes.
> - Consistency builds trust — users learn the patterns once and reuse them everywhere.
> - It directly affects business outcomes like engagement, conversion, and retention.
> - It's the bridge between what a product *can* do and whether people actually *enjoy* doing it.

## Example
Consider two versions of a settings page. Version A is a single wall of identical-looking options. Version B groups options into labeled sections, makes the primary "Save" button stand out with contrast, and aligns everything on a clear grid. Same features — but version B applies hierarchy, proximity, and contrast so users find what they need at a glance.

## Diagram
```mermaid
flowchart TD
  D[Design] --> H[Visual hierarchy]
  D --> C[Contrast]
  D --> P[Proximity grouping]
  D --> B[Balance]
  D --> K[Consistency]
  H --> U[Usable, clear interface]
  C --> U
  P --> U
  B --> U
  K --> U
```

> [!warning] Common pitfalls
> - **Mistaking pretty for good.** A striking look that confuses users is bad design; clarity comes first.
> - **Inconsistency.** Buttons, spacing, and colors that vary across screens make a product feel unreliable.
> - **Designing for yourself.** What feels obvious to the maker may baffle real users; validate with people.
> - **Skipping hierarchy.** When everything is emphasized, nothing stands out and users get lost.

## Review
What is design in a frontend context?::The deliberate shaping of how an interface looks and behaves to make it clear, consistent, and pleasant to use. #flashcard
Name three visual design principles.::Hierarchy, contrast, proximity (also balance and consistency). #flashcard
Why isn't good design just about looking nice?::Its main job is organizing information so the product is easy and pleasant to use, not just decorative. #flashcard

## Related concepts
- [[Usability]] — good design's primary aim, ease of use
- [[Accessibility]] — designing so everyone, including disabled users, can use the product
- [[Responsive Design]] — adapting design across screen sizes
- [[User Experience]] — the overall experience design shapes
- Components — reusable building blocks that keep design consistent

> [!info]- Learn more
> - [5 Principles of Visual Design in UX – Nielsen Norman Group](https://www.nngroup.com/articles/principles-visual-design/)
> - [7 Key UI Design Principles – Figma](https://www.figma.com/resource-library/ui-design-principles/)
> - [12 Principles of Visual Design – GeeksforGeeks](https://www.geeksforgeeks.org/blogs/principles-of-visual-design-that-every-ui-designer-should-know/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
