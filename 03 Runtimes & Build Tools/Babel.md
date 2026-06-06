---
title: "Babel"
aliases: []
tags: ["runtimes-build/transpiler", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Transpiler"
status: new
level: intermediate
---

# Babel

> [!abstract] In a nutshell
> A tool that converts modern JavaScript into versions older browsers understand.

## What it is
Babel is a [[Transpiler]] for [[JavaScript]]. A transpiler takes code written in one version of a language and rewrites it into an equivalent older version. Babel's main job is to let you write today's newer, nicer JavaScript while still producing code that runs in older browsers that haven't caught up to the latest features.

JavaScript keeps gaining new syntax through the [[ECMAScript]] standard, but not every browser on every device supports the newest features right away. Babel reads your modern code and translates the new bits into older equivalents that do the same thing, so your app doesn't break for someone on an older phone or browser.

It's like a translator who takes a speech written in modern slang and rephrases it into plain, formal English that an older audience will fully understand — the meaning stays identical, only the wording changes to match what the listener knows.

> [!tip] Why it matters
> - Lets you safely use the latest JavaScript features without abandoning users on older browsers.
> - Removes the guesswork of "can I use this syntax yet?" — you write modern code and Babel handles compatibility.
> - Often runs as a step inside a [[Bundler]] like [[Webpack]], so it fits quietly into the existing [[Build process]].

## Example
Converting modern ES2022 syntax down to older ES5 that legacy browsers accept:

```javascript
// modern input
const greet = (name) => `Hi ${name}`;

// Babel output (older ES5)
var greet = function (name) { return "Hi " + name; };
```

The arrow function and template string become an old-style function and string concatenation — same behavior, broader support.

> [!warning] Common pitfalls
> - Assuming Babel adds missing browser features — it only rewrites syntax; some features still need a separate "polyfill" library at runtime.
> - Forgetting to configure which browsers you target, so Babel either does too little or bloats the output by over-converting.
> - Confusing transpiling with a true [[Compiler]] that produces machine code — Babel turns JavaScript into other JavaScript.

## Review
What problem does Babel solve for JavaScript developers?::It rewrites modern JavaScript syntax into older equivalents so your code still runs in browsers that don't support the newest features. #flashcard
Why isn't Babel the same as a true compiler?::Babel transpiles JavaScript into other (older) JavaScript, whereas a compiler translates source code into machine code. #flashcard
Why might Babel alone not be enough to support an older browser?::It only rewrites syntax; entirely missing features (like Promise) still need a separate polyfill library at runtime. #flashcard

> [!info]- Learn more
> - [Babel (official site)](https://babeljs.io/)
> - [Babel (transcompiler) - Wikipedia](https://en.wikipedia.org/wiki/Babel_(transcompiler))
> - [What is Babel Transpiler? - Educative](https://www.educative.io/answers/what-is-babel-transpiler)

## Related concepts
- [[Transpiler]] — A compiler that converts one high-level language into another high-level language.
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[ECMAScript]] — The official standardized specification that JavaScript implements.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
