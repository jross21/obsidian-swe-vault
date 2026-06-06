---
title: "State management"
aliases: []
tags: ["frontend/concept", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# State management

> [!abstract] In a nutshell
> Tools and patterns for tracking and sharing data across a frontend app.

## What it is
In a frontend app, "state" is the current data the app is holding right now — which user is logged in, what's in the shopping cart, whether a menu is open. State management is the set of tools and patterns for keeping that data organized, up to date, and consistent across all the different parts of the screen that need it. The tricky part is that many components may need the same piece of data, and they all have to stay in sync when it changes.

Imagine a busy restaurant kitchen with one shared whiteboard listing every table's current order. The waiters, the chefs, and the cashier all read from and update that one board. If everyone kept their own private notes instead, orders would quickly fall out of sync. State management is that shared whiteboard for your app's data — a single, trusted source everyone reads from and updates.

Because a [[Frontend]] is built from many small pieces, and a [[Component]] often needs to react to changes another component made, frameworks like [[React]] provide built-in [[State]] handling, and dedicated libraries like [[Redux]], Zustand, and Vuex add more structure for bigger apps.

> [!tip] Why it matters
> - It keeps complex UIs in sync, so the cart icon, checkout page, and order summary all show the same numbers.
> - Done poorly, it's a major source of [[Bug]]s — stale data, two screens disagreeing, mysterious updates.
> - As an app grows, ad-hoc data passing becomes tangled; a clear state pattern keeps it maintainable.

## Example
In a shopping app, the cart count in the header, the cart page, and the checkout total all read from one shared state. When the user adds an item, you update that single source and every screen reflects it instantly:

```js
// One central store holds the cart; components subscribe to it
store.addItem(product);   // update once...
// ...and the header badge, cart page, and total all re-render in sync
```

## Diagram
```mermaid
flowchart TD
    Store[Central store] -->|subscribe| Header[Header cart badge]
    Store -->|subscribe| CartPage[Cart page]
    Store -->|subscribe| Total[Checkout total]
    User[User adds item] -->|update once| Store
```

> [!warning] Common pitfalls
> - Reaching for a heavy library like [[Redux]] on a tiny app where simple built-in [[State]] would do.
> - Storing the same data in two places, which inevitably drift apart and cause confusing bugs.
> - Putting everything in global state when some data should stay local to one [[Component]].
> - Mutating state directly instead of updating it through the agreed pattern, so the UI doesn't notice the change.

## Review
What problem does state management solve in a frontend app?::Keeping shared data organized, up to date, and consistent across the many components that read from and update it. #flashcard
What is the "shared whiteboard" analogy for state management?::A single trusted source of data everyone reads from and updates, instead of each component keeping private, drifting copies. #flashcard
Why is storing the same data in two places a common pitfall?::The two copies inevitably drift apart, producing stale data and confusing bugs where screens disagree. #flashcard

> [!info]- Learn more
> - [Redux — predictable state management (official site)](https://redux.js.org/)
> - [State Management in React – Hooks, Context API and Redux (GeeksforGeeks)](https://www.geeksforgeeks.org/reactjs/state-management-in-react-hooks-context-api-and-redux/)

## Related concepts
- [[State]] — The current data a program or component holds at a moment in time.
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[Redux]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
