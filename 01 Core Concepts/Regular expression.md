---
title: "Regular expression (regex)"
aliases: ["Expression", "regex", "Regular expression (regex)"]
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Regular expression

> [!abstract] In a nutshell
> A compact pattern language for finding and matching text.

## What it is
A regular expression (or "regex") is a small, dense language for describing patterns in text. Instead of searching for one exact word, you describe the *shape* of what you're looking for — "five digits in a row," or "an email-looking thing," or "any word starting with a capital letter." The computer then finds every piece of text that fits that shape.

Think of it like a wildcard search on steroids, or like a fill-in-the-blank stencil. You hold the stencil up against a wall of text, and anything that lines up with the cut-out pattern shines through. The pattern can be loose ("any digit") or strict ("exactly this, in exactly this order").

Regex shows up in search-and-replace boxes, code editors, command-line tools, and almost every programming language. The symbols look cryptic at first, but each one is just a shorthand for "match this kind of character."

> [!tip] Why it matters
> - It's a powerful tool for searching, validating, and transforming [[String|strings]] — checking that an email or phone number is well-formed, for instance.
> - It can do in one line what would take dozens of lines of hand-written character-checking code.
> - It's a near-universal skill: the same patterns work across editors, terminals, and languages.

## Example
```
\d{5}
```
This pattern matches a US zip code: `\d` means "any digit" and `{5}` means "exactly five of them," so it matches `90210` or `10001` but not `abc` or `1234`.

> [!warning] Common pitfalls
> - Regex is famously hard to read later — even the author often struggles to decode their own pattern. Comment what it does.
> - It's easy to make a pattern too greedy or too loose, matching more (or less) than you intended.
> - Trying to parse complex nested formats like HTML with regex; for those, use a real [[Parsing|parser]] instead.

## Review
What is a regular expression?::A compact pattern language for describing the shape of text, so a computer can find, validate, or transform every piece of text that matches. #flashcard
What does the pattern `\d{5}` match?::Exactly five digits in a row (like a US zip code) — `\d` means any digit and `{5}` means five of them. #flashcard
When should you avoid using regex?::For parsing complex nested formats like HTML; use a real parser instead. #flashcard

> [!info]- Learn more
> - [Regular expressions (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions)
> - [Regular expression HOWTO (Python docs)](https://docs.python.org/3/howto/regex.html)

## Related concepts
- [[String]]
- [[Parsing]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
