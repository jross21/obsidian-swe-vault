---
title: "Component"
aliases: []
tags: ["frontend/concept", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# Component

> [!abstract] In a nutshell
> A self-contained, reusable piece of user interface with its own logic and look.

## What it is
A component is a building block of a user interface. Instead of writing a whole web page as one enormous file, you split it into small, independent pieces, each responsible for one part of the screen. A button, a search box, a navigation bar, a product card, these can each be their own component. A component bundles together its appearance, its content, and the small bit of logic that makes it behave (like what happens when you click it).

The power of components is reuse and composition. You build a component once, then drop it in wherever you need it, even many times on the same page. You can also nest components inside each other: a "product card" might contain a "rating stars" component and an "add to cart" button component. This is the core model behind modern frontend tools like [[React]], [[Vue.js]], and [[Angular]].

Think of LEGO bricks. Each brick is a self-contained piece you can snap together with others. You can reuse the same brick design across many projects, and assemble simple bricks into complex creations. Components are the LEGO bricks of a user interface.

> [!tip] Why it matters
> - Components are the building-block model behind essentially all modern [[Frontend|frontends]].
> - Reuse means you fix or improve something in one place and it updates everywhere it's used.
> - Breaking a page into small pieces makes a big app far easier to understand, test, and maintain.

## Example
A reusable `Button` component is defined once, then reused across the app. You can pass it different settings ([[Props]]) so the same component shows different text or colors:
```jsx
<Button label="Save" color="green" />
<Button label="Cancel" color="gray" />
```

> [!warning] Common pitfalls
> - Making one giant "do everything" component instead of splitting it into smaller, focused pieces.
> - Copy-pasting similar UI instead of turning it into a single reusable component.
> - Tangling components together so tightly that you can't reuse one without dragging the others along.

## Review
What is a component in a user interface?::A self-contained, reusable building block responsible for one part of the screen, bundling its appearance, content, and behavior logic together. #flashcard
What two properties give components their power?::Reuse (build once, drop in wherever needed, even many times) and composition (nesting components inside each other to build complex UIs). #flashcard
How do you make the same component show different text or colors?::By passing it different settings via props, so one reusable component can be configured for many uses. #flashcard

> [!info]- Learn more
> - [Building Reusable UI Components in React — DEV Community](https://dev.to/addwebsolutionpvtltd/building-reusable-ui-components-in-react-clean-scalable-approach-gp1)
> - [Mastering reusable frontend in React — Educative](https://www.educative.io/blog/reusable-front-end-components-react)

## Related concepts
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Props]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
