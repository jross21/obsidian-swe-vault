---
title: "JavaScript"
aliases: []
tags: ["programming-languages/web", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web"
status: new
level: intermediate
---

# JavaScript

> [!abstract] In a nutshell
> The language of the web browser; also runs servers via Node.js.

## What it is
JavaScript is the programming language that runs inside every web browser. When a web page does something interactive — a button reacts to your click, a menu slides open, a form warns you that you forgot a field — JavaScript is almost always what's making it happen. The browser reads the [[HTML]] for structure, the [[CSS]] for looks, and runs the JavaScript to make things move and respond.

For a long time JavaScript lived only in the browser. Then [[Node.js]] came along and let the same language run on servers too, so a single developer can write both the [[Frontend]] (what users see) and the [[Backend]] (the behind-the-scenes logic) in one language.

Think of a web page like a puppet theater: HTML is the puppets and props, CSS is the costumes and lighting, and JavaScript is the puppeteer pulling the strings to make everything come alive.

> [!tip] Why it matters
> - It is unavoidable for anything interactive on the web — no other language runs natively in browsers.
> - Using one language for both front and back end means less context-switching and shared code.
> - It has the largest ecosystem of any language, so there's a ready-made tool or library for almost everything.

## Example
```javascript
// Make a button show an alert when clicked
document.querySelector("#hello").addEventListener("click", () => {
  alert("Hi there!");
});
```
This finds a button on the page and runs a small [[Function]] every time someone clicks it.

> [!warning] Common pitfalls
> - JavaScript is dynamically typed, so a [[Variable]] can hold a number one moment and text the next — this flexibility hides bugs that [[TypeScript]] would catch.
> - Its quirky equality rules (`==` vs `===`) surprise beginners; prefer the stricter `===`.
> - Code runs asynchronously a lot, so things don't always happen in the order you wrote them.

## Review
What three roles do HTML, CSS, and JavaScript play in a web page?::HTML provides the structure, CSS provides the looks, and JavaScript makes things move and respond. #flashcard
How did Node.js change where JavaScript can run?::It let JavaScript run on servers too, so one developer can write both the frontend and backend in a single language. #flashcard
Why might a JavaScript bug hide that TypeScript would catch?::JavaScript is dynamically typed, so a variable can hold a number one moment and text the next without complaint. #flashcard

> [!info]- Learn more
> - [JavaScript (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
> - [JavaScript Guide: Introduction (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Introduction)

## Related concepts
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[TypeScript]] — JavaScript with added static types that catch errors before running.
- [[ECMAScript]] — The official standardized specification that JavaScript implements.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
