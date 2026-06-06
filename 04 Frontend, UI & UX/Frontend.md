---
title: "Frontend"
aliases: []
tags: ["frontend/concept", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# Frontend

> [!abstract] In a nutshell
> The part of an application users see and interact with, running in their browser or device.

## What it is
The frontend is everything a user actually sees and touches in an app — the screens, buttons, text, forms, menus, and images. It runs on the user's own device, whether that's a web browser, a phone, or a desktop app, and it's where design turns into something a person can click and tap.

The frontend handles presentation and interaction: it shows information, takes input, and reacts to what the user does. It works hand in hand with the [[Backend]], the hidden server-side part that stores data and does the heavy logic. The frontend asks the backend for information and displays it nicely; the backend never shows its face to the user directly.

Think of a restaurant. The frontend is the dining room — the menu, the table, the waiter taking your order and bringing your food. The kitchen out back (the backend) does the cooking, but you experience the meal through the dining room. A great dining room can't fix bad food, and great food can't fix a chaotic dining room; you need both.

> [!tip] Why it matters
> - It's the entire user-facing experience — first impressions, ease of use, and trust all live here.
> - It's where visual design ([[UI]]) and how-it-feels-to-use ([[UX]]) meet real code.
> - It directly affects whether people enjoy a product or give up on it, no matter how good the backend is.

## Example
A typical frontend is built from [[HTML]] for structure, CSS for styling, and [[JavaScript]] for behavior:

```html
<button onclick="submitForm()">Sign up</button>
```

That single button — its label, its look, and what happens when clicked — is frontend work the user sees and uses directly.

> [!warning] Common pitfalls
> - Assuming the frontend is "just the design" — it's real, often complex code handling state, input, and edge cases.
> - Putting sensitive logic or secrets in the frontend, where any user can inspect it; that belongs in the [[Backend]].
> - Confusing the frontend (the whole user-facing layer) with the [[UI]] (specifically the visual elements within it).
> - Forgetting that the frontend runs on the user's device, so it must handle slow networks and varied screen sizes.

## Review
Why does the frontend run on the user's own device rather than a server?::Because it handles presentation and interaction directly with the user, so it must render screens and respond to input where the user is. #flashcard
What is the difference between the frontend and the UI?::The frontend is the whole user-facing layer (code handling state, input, and edge cases), while the UI is specifically the visual elements within it. #flashcard
Why should secrets and sensitive logic never live in the frontend?::Any user can inspect frontend code on their device, so sensitive logic and secrets belong in the backend. #flashcard

> [!info]- Learn more
> - [Front-end web development - Wikipedia](https://en.wikipedia.org/wiki/Front-end_web_development)
> - [What is a Front-End Developer - W3Schools](https://www.w3schools.com/whatis/whatis_frontenddev.asp)
> - [Frontend Development - GeeksforGeeks](https://www.geeksforgeeks.org/blogs/front-end-development/)

## Connections
contrast:: [[Backend]]

## Related concepts
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[UI]] — Everything a user interacts with: buttons, screens, layout, visuals.
- [[UX]] — The overall feel and ease of using a product, end to end.
- [[HTML]] — The markup language that defines the structure and content of web pages (not a programming language).

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
