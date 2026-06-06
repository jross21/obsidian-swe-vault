---
title: "JSX"
aliases: []
tags: ["frontend/more-concepts", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# JSX

> [!abstract] In a nutshell
> JSX is a syntax extension for JavaScript that lets you write HTML-like markup directly inside your JavaScript code.

## What it is
JSX stands for "JavaScript XML." It's a special way of writing code, used mainly with [[React]], that lets you mix HTML-looking tags right into your JavaScript. Instead of building user interface elements with awkward function calls, you write something that reads almost like the web page itself.

Browsers don't understand JSX directly. A build tool (commonly [[Babel]]) translates, or "transpiles," your JSX into plain JavaScript function calls before it runs. So JSX is really a convenience layer — friendlier to read and write — that gets converted into normal code behind the scenes.

Think of JSX like writing a recipe in plain, readable English when the kitchen robot only understands machine instructions. You write the friendly version; a translator turns it into the precise commands the robot needs.

> [!tip] Why it matters
> - Makes UI code easier to read because the markup sits next to the logic that controls it.
> - It's the standard way to build interfaces in React, the most popular frontend library.
> - Lets you embed live JavaScript values inside markup using curly braces.
> - Helps tools give better, more useful error messages.

## Example
```jsx
function Welcome({ name }) {
  return <h1>Hello, {name}!</h1>;
}
```
The `<h1>` looks like HTML but lives inside JavaScript, and `{name}` injects a live value. A tool like Babel converts this into a plain `React.createElement` call before the browser runs it.

## Diagram
```mermaid
flowchart LR
    A[JSX you write] --> B[Babel transpiles]
    B --> C[Plain JavaScript calls]
    C --> D[Browser renders UI]
```

> [!warning] Common pitfalls
> - Using `class` instead of `className` — since JSX is JavaScript, it uses camelCase attribute names.
> - Forgetting that JSX needs a build step; it won't run in a browser as-is.
> - Returning multiple top-level tags without wrapping them in a single parent element.
> - Confusing JSX (the syntax) with [[React]] (the library that popularized it).

## Review
What does JSX stand for and what is it?::JavaScript XML, a syntax extension that lets you write HTML-like markup inside JavaScript. #flashcard
How does JSX run in a browser?::A tool like Babel transpiles it into plain JavaScript function calls first. #flashcard
Why does JSX use className instead of class?::Because JSX is closer to JavaScript, where class is a reserved word, so attributes use camelCase. #flashcard

## Related concepts
- [[React]] — the library that popularized JSX.
- [[JavaScript]] — the language JSX extends.
- [[HTML]] — JSX markup resembles HTML.
- [[Babel]] — the tool that transpiles JSX to JavaScript.
- [[Component]] — JSX is used to describe what components render.

> [!info]- Learn more
> - [Introducing JSX - React](https://legacy.reactjs.org/docs/introducing-jsx.html)
> - [JSX (JavaScript) - Wikipedia](https://en.wikipedia.org/wiki/JSX_(JavaScript))
> - [The Uncomplicated Guide to JSX Syntax - Kinsta](https://kinsta.com/blog/what-is-jsx/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
