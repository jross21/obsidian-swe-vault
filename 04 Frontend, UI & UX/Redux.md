---
title: "Redux"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Redux

> [!abstract] In a nutshell
> A JavaScript library that keeps all of an app's shared data in one central place and changes it only through a strict, predictable set of rules.

## What it is
Redux is a tool for managing the "state" of an app — the data that changes over time, like who is logged in, what's in the shopping cart, or which items are loaded. Instead of letting many different parts of the app each hold their own copy of that data, Redux puts it all in one central box called the *store*.

The catch is that you can't just reach into the box and scribble on it. To change anything, you have to send a small message describing what happened (an *action*), and a plain function (a *reducer*) reads that message and produces the new version of the data. Everything flows in one direction, which makes the app easy to reason about.

Think of Redux like a bank. You can't walk into the vault and rearrange the money yourself. You fill out a slip describing the transaction (the action), a teller processes it according to fixed rules (the reducer), and the official ledger (the store) is updated. Every change is recorded and traceable.

> [!tip] Why it matters
> - Keeps shared data consistent across a big app, so two screens never disagree about the same fact.
> - Makes bugs easier to track because every change comes from a logged action.
> - Enables powerful features like undo/redo, saving state to disk, and "time-travel" debugging.
> - Most useful in large apps; for small apps it can be overkill.

## Example
```javascript
// A reducer: takes the old state + an action, returns new state
function counter(state = { value: 0 }, action) {
  switch (action.type) {
    case 'increment':
      return { value: state.value + 1 };
    case 'decrement':
      return { value: state.value - 1 };
    default:
      return state;
  }
}
// To change state you dispatch an action, never edit directly:
store.dispatch({ type: 'increment' });
```
Sending the `increment` action is the only way to bump the counter — the reducer decides the result.

## Diagram
```mermaid
flowchart LR
  UI[User clicks button] --> A[Dispatch action]
  A --> R[Reducer computes new state]
  R --> S[Store updated]
  S --> UI2[UI re-renders with new data]
```

> [!warning] Common pitfalls
> - Reaching for Redux on tiny apps where simple component state would do — adds needless boilerplate.
> - Mutating state directly inside a reducer instead of returning a brand-new object.
> - Forgetting reducers must be *pure* — no network calls or random values inside them.
> - Storing everything in Redux, even data only one component needs.

## Review
What problem does Redux solve?::It centralizes an app's shared data so different parts stay consistent and changes are predictable. #flashcard
What are the three core pieces of Redux?::The store (holds state), actions (describe what happened), and reducers (compute new state). #flashcard
Why can't you change Redux state directly?::All changes must go through dispatched actions and reducers, which keeps every change traceable and predictable. #flashcard

## Connections
prerequisite:: [[Pure function]]

## Related concepts
- [[State]] — the changing data Redux is designed to manage
- [[React]] — the UI library Redux is most often paired with
- [[Component]] — the building blocks that read from and update the store
- [[Pure function]] — what every reducer must be
- Single source of truth — the principle behind Redux's central store

> [!info]- Learn more
> - [Redux official site](https://redux.js.org/)
> - [Getting Started with Redux - GeeksforGeeks](https://www.geeksforgeeks.org/reactjs/getting-started-with-redux-simplifying-state-management-in-react/)
> - [Understanding Redux: A tutorial with examples - LogRocket](https://blog.logrocket.com/understanding-redux-tutorial-examples/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
