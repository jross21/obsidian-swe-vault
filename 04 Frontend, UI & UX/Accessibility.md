---
title: "Accessibility (a11y)"
aliases: ["a11y", "Accessibility (a11y)"]
tags: ["frontend/design", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Design"
status: new
level: intermediate
---

# Accessibility

> [!abstract] In a nutshell
> Designing software usable by people with disabilities.

## What it is
Accessibility (often shortened to "a11y" — the "a", then 11 letters, then "y") means building software that everyone can use, including people who are blind, have low vision, are deaf, have limited mobility, or experience cognitive differences. In practice it means your app works with screen readers, can be navigated by keyboard alone, has readable color contrast, and doesn't rely on hearing or precise mouse movements.

Think of a building with both stairs and a ramp. The ramp doesn't only help wheelchair users — it also helps parents with strollers and delivery workers with carts. Designing for accessibility is like adding the ramp: it removes barriers for some people and quietly makes things better for everyone.

Accessibility is a core part of good [[UX]] and a responsibility of the [[Frontend]]. A lot of it comes from using [[Semantic HTML]] — choosing the right building blocks (a real button, a proper heading) so assistive technology understands the page instead of guessing.

> [!tip] Why it matters
> - It's an ethical baseline: people with disabilities deserve to use the same products as everyone else.
> - It's frequently a legal requirement, and lawsuits over inaccessible sites are common.
> - It widens your audience — a large share of the population has some kind of disability.
> - Many fixes (clear labels, keyboard support, good contrast) improve the experience for all users, not just some.

## Example
A button coded as a real `<button>` is automatically announced by screen readers and works with the Enter key. A "button" faked with a styled `<div>` looks the same but is invisible to assistive tech:

```html
<!-- Accessible: screen readers announce it, keyboard works -->
<button>Add to cart</button>

<!-- Inaccessible: just a styled box, no built-in meaning -->
<div class="btn">Add to cart</div>
```

> [!warning] Common pitfalls
> - Treating accessibility as an afterthought to bolt on at the end, when it's far cheaper to build in from the start.
> - Relying on color alone to convey meaning (e.g., red = error) so colorblind users miss it.
> - Using `<div>` for everything instead of [[Semantic HTML]] elements that carry built-in meaning.
> - Forgetting alt text on images and labels on form fields, leaving screen-reader users lost.

## Review
Why is "a11y" the shorthand for accessibility?::It is a numeronym — the letter "a", then the 11 letters between, then "y". #flashcard
Why use a real `<button>` instead of a styled `<div>` for a clickable control?::A real `<button>` is automatically announced by screen readers and works with the keyboard, while a styled `<div>` is invisible to assistive technology. #flashcard
Give one reason accessibility benefits all users, not only those with disabilities.::Fixes like clear labels, good color contrast, and keyboard support improve the experience for everyone (the "curb-cut" effect). #flashcard

> [!info]- Learn more
> - [Accessibility (React docs)](https://legacy.reactjs.org/docs/accessibility.html)
> - [Writing HTML for Screen Reader Users (The A11Y Collective)](https://www.a11y-collective.com/blog/html-screen-reader/)

## Related concepts
- [[UX]] — The overall feel and ease of using a product, end to end.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Semantic HTML]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
