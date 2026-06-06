---
title: "License (software)"
aliases: ["License (software)", "software"]
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# License

> [!abstract] In a nutshell
> The legal terms governing how software can be used, modified, and shared.

## What it is
A software license is the set of legal rules attached to a piece of code that say what you're allowed — and not allowed — to do with it. Can you use it in a commercial product? Modify it? Sell your modified version? Must you give credit, or share your own changes? The license answers all of that.

Think of it like the terms on a parking ticket machine or a rental agreement. The car is available, but the contract spells out how long you can keep it, whether you can lend it to a friend, and what happens if you damage it. A software license does the same job for code: it grants you permission *under specific conditions*.

This matters even for [[Open source]] code. "Open" means you can see and use it, but the license still defines the rules. Code with no license at all is, by default, *not* free to reuse.

> [!tip] Why it matters
> - Using code with the wrong license can create real legal risk for a company — including being forced to open-source your own private code.
> - Licenses range from very permissive (do almost anything) to "copyleft" (you must share your changes under the same terms).
> - Picking the right license for your *own* project controls how others can build on it.

## Example
A few common licenses, from most to least permissive:
- **MIT** — do almost anything, just keep the copyright notice.
- **Apache 2.0** — similar to MIT, with explicit patent protections.
- **GPL** — you may use and modify it, but if you distribute your version, you must share your source code too.

> [!warning] Common pitfalls
> - Assuming code on the internet is free to use. No license usually means "all rights reserved" — you have no permission by default.
> - Mixing incompatible licenses in one project, which can put you in legal violation.
> - Copying GPL code into a closed-source [[Proprietary]] product, which can legally obligate you to release your own source.

## Review
What is the practical difference between a permissive license (e.g. MIT) and a copyleft license (e.g. GPL)?::Permissive lets you reuse code even in closed-source products with no obligation to share; copyleft requires you to release your changes under the same open terms when you distribute. #flashcard
What does code with no license at all mean for someone who wants to reuse it?::By default it is "all rights reserved" — you have no permission to use it. #flashcard
Why can copying GPL code into a proprietary product be risky?::Distributing a GPL-based version can legally obligate you to release your own source code. #flashcard

> [!info]- Learn more
> - [Choose a License](https://choosealicense.com/licenses/)
> - [Licenses (Open Source Initiative)](https://opensource.org/licenses)

## Related concepts
- [[Open source]] — Software whose source code is freely available to view, use, and often modify.
- [[Proprietary]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
