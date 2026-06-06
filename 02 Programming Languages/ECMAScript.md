---
title: "ECMAScript"
aliases: []
tags: ["programming-languages/web-standard", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web (standard)"
status: new
level: intermediate
---

# ECMAScript

> [!abstract] In a nutshell
> The official standardized specification that [[JavaScript]] implements.

## What it is
ECMAScript is the rulebook for the language most people call [[JavaScript]]. It is a written specification — a long, precise document — that says exactly how the language should behave: what keywords exist, how numbers work, what an arrow function does, and so on. Browser makers and runtime builders then read that document and build something that follows the rules.

Think of it like the official rules of football, published by a governing body. The rulebook is "ECMAScript." The actual matches you watch — different teams, different stadiums — are like the different JavaScript engines (in Chrome, Firefox, [[Node.js]]). They all play the same game because they all follow the same rulebook.

This is why you see names like "ES6," "ES2015," or "ES2020." Those are just versions of the ECMAScript specification, released over the years. "ES" stands for ECMAScript and the number is the version or year.

> [!tip] Why it matters
> - It explains the confusing version names: ES6 and ES2015 are the same thing (the 6th edition, published in 2015).
> - It is the reason JavaScript behaves consistently across different browsers and runtimes.
> - New language features (like arrow functions or `async/await`) arrive through new ECMAScript editions, so knowing the edition tells you what features you can rely on.

## Example
ES2015 (ES6) added arrow functions, a shorter way to write functions:

```js
// Old style
const double = function (n) { return n * 2; };
// ES2015 arrow function
const double = (n) => n * 2;
```

Both do the same thing; the arrow syntax only became standard because the ECMAScript 2015 spec defined it.

> [!warning] Common pitfalls
> - Thinking ECMAScript and [[JavaScript]] are different languages — ECMAScript is the standard, JavaScript is the popular implementation of it.
> - Confusing the version numbers: "ES6" and "ES2015" name the exact same edition.
> - Assuming every browser supports the newest edition — older environments may need a [[Transpiler]] to convert new syntax into older code they understand.

## Review
What is the relationship between ECMAScript and JavaScript?::ECMAScript is the standardized specification (rulebook); JavaScript is the popular implementation that follows it. #flashcard
Why do "ES6" and "ES2015" refer to the same thing?::They both name the 6th edition of the ECMAScript spec, which was published in 2015. #flashcard
How do new language features like arrow functions or async/await become standard?::They arrive through new editions of the ECMAScript specification. #flashcard

> [!info]- Learn more
> - [ECMA-262 - Ecma International](https://ecma-international.org/publications-and-standards/standards/ecma-262/)
> - [ECMAScript Language Specification](https://262.ecma-international.org/)
> - [ECMAScript - Wikipedia](https://en.wikipedia.org/wiki/ECMAScript)

## Related concepts
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[Transpiler]] — A compiler that converts one high-level language into another high-level language.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
