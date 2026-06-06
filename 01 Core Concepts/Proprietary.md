---
title: "Proprietary"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Proprietary

> [!abstract] In a nutshell
> Proprietary describes software (or technology) that is owned and controlled by a company, with legal restrictions on using, copying, or modifying it, the opposite of open source.

## What it is
When something is called proprietary, it means a person or company legally owns it and keeps tight control over it. Proprietary software is protected by copyright and licenses that restrict what you can do with it: typically you can run it, but you can't see how it was built, change it, or share copies freely. It's often called closed-source because the underlying source code is hidden.

This is the opposite of open source, where the code is published for anyone to read, modify, and redistribute. Proprietary products are usually sold or licensed for a fee and come with vendor-backed support, updates, and accountability. Familiar examples include Microsoft Windows, Adobe Photoshop, and most commercial mobile apps.

Think of proprietary software like a restaurant's secret recipe. You can buy and enjoy the dish, but the kitchen won't hand you the recipe, and you certainly can't sell your own version. Open source, by contrast, is like a published cookbook anyone can copy and adapt.

> [!tip] Why it matters
> - It shapes what you're legally allowed to do with a tool: read the code, modify it, redistribute it, or only use it.
> - Choosing proprietary vs. [[Open source]] affects cost, support, customization, and lock-in to a vendor.
> - Understanding it helps you read software licenses and avoid accidentally violating terms.

## Example
A typical proprietary license summary reads like this:
```text
LICENSE: You are granted a non-exclusive, non-transferable
right to USE this software on one device.
You may NOT: copy, reverse-engineer, modify, or
redistribute the software or its source code.
The vendor retains all ownership and rights.
```
Compare that to an open-source MIT license, which explicitly lets you use, copy, modify, and sell the software, the legal restrictions are what make something proprietary.

## Diagram
```mermaid
flowchart TD
    A[Software] --> B{Source code public and modifiable?}
    B -- Yes --> C[Open source]
    B -- No, owner controls it --> D[Proprietary / closed source]
    D --> E[Use it under a license]
    D --> F[Cannot view, modify, or share freely]
```

> [!warning] Common pitfalls
> - Assuming "proprietary" and "closed-source" are identical; some proprietary software is source-available but still legally restricted.
> - Thinking proprietary always means paid, some is free to use but still owned and restricted (freeware).
> - Ignoring the license terms; using proprietary software in ways the license forbids can be a legal violation.

## Review
What does it mean for software to be proprietary?::It is owned and controlled by a company, with legal restrictions on using, copying, or modifying it. #flashcard
What is the opposite of proprietary software?::Open-source software, whose code is freely viewable, modifiable, and shareable. #flashcard
Why is proprietary software often called closed-source?::Because its source code is hidden from users and not available to modify. #flashcard

## Connections
prerequisite:: [[Source code]]

## Related concepts
- [[Open source]] — software whose code is freely viewable and modifiable, the opposite model
- [[License]] — the legal terms that define what you can do with software
- [[Source code]] — the human-readable code that proprietary software keeps hidden
- Vendor lock-in — dependence on one proprietary vendor that's hard to leave
- Intellectual property — the legal ownership that makes software proprietary

> [!info]- Learn more
> - [Proprietary software - Wikipedia](https://en.wikipedia.org/wiki/Proprietary_software)
> - [Open Source vs. Closed Source Software - Splunk](https://www.splunk.com/en_us/blog/learn/open-vs-closed-source-software.html)
> - [Open-Source Software vs. Proprietary Software: What to Know - Heavybit](https://www.heavybit.com/library/article/open-source-vs-proprietary)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
