---
title: "React"
aliases: []
tags: ["frontend/framework-/-library", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "Framework / library"
status: new
level: intermediate
---

# React

> [!abstract] In a nutshell
> A popular JavaScript library for building user interfaces out of reusable components.

## What it is
React is a [[JavaScript]] tool for building the visible part of web apps, the [[Frontend]]. Instead of writing one giant page, you break the interface into small, reusable pieces called [[Component|components]], like a search bar, a profile card, or a button. You build each piece once and reuse it wherever you need it.

React's big idea is that you describe what the screen should look like for a given set of data, and React figures out how to update the actual page when that data changes. You don't manually hunt down and edit page elements; you change the data, and React efficiently updates the [[DOM]] to match. Many developers write their components using [[JSX]], a syntax that looks like HTML mixed into JavaScript.

Think of building with LEGO bricks. Each brick (component) is a self-contained piece you can snap together with others. You can reuse the same brick design across many projects, and rearranging your creation is just a matter of moving bricks around rather than rebuilding from raw plastic.

> [!tip] Why it matters
> - It's the most widely used frontend technology, which means a huge job market and a massive ecosystem of tools and tutorials.
> - Reusable [[Component|components]] make large apps easier to build, maintain, and keep consistent.
> - It powers full-featured frameworks like [[Next.js]], so learning React opens the door to many modern tools.

## Example
```jsx
function Greeting({ name }) {
  return <h1>Hello, {name}!</h1>;
}

// Reuse it anywhere with different data:
<Greeting name="Sam" />
<Greeting name="Alex" />
```
`Greeting` is a reusable component; passing a different `name` ([[Props]]) renders a different greeting.

> [!warning] Common pitfalls
> - Confusing React (a library focused on the UI) with a full framework — for things like routing you often add tools such as [[Next.js]].
> - Trying to manually change the [[DOM]] directly, which fights against how React works; let React manage the screen for you.
> - Cramming too much into one giant component instead of splitting it into smaller, reusable pieces.

## Review
What is React's big idea about how the screen updates?::You describe what the screen should look like for given data, and React figures out how to efficiently update the DOM when that data changes. #flashcard
What are components in React?::Small, reusable pieces of an interface (like a search bar or button) that you build once and reuse wherever needed. #flashcard
Why is trying to manually change the DOM directly an anti-pattern in React?::It fights against how React works; you should change the data and let React manage updating the screen for you. #flashcard

> [!info]- Learn more
> - [React - Official Documentation](https://react.dev/)
> - [Built-in React Components - React](https://react.dev/reference/react/components)

## Related concepts
- [[Component]] — A self-contained, reusable piece of UI with its own logic and look.
- [[JSX]]
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Next.js]] — A React framework adding routing, server rendering, and full-stack features.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
