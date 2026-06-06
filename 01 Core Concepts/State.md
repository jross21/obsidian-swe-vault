---
title: "State"
aliases: []
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# State

> [!abstract] In a nutshell
> The current data a program or component is holding at a given moment in time.

## What it is
State is simply "what the program knows right now." It's the snapshot of all the values that can change as the software runs: who is logged in, what's in the shopping cart, whether a switch is on or off, how far you've scrolled. Change any of these and you've changed the state.

State lives in [[Variable]] storage and other in-memory structures. As a user clicks, types, and navigates, the state updates to reflect what's happening. The screen you see is usually just a picture of the current state at this instant.

Think of the dashboard of a car. The speed, the fuel level, the gear you're in, whether the lights are on, that whole collection of "current readings" is the car's state. It changes constantly as you drive, and at any moment it tells you exactly where things stand.

> [!tip] Why it matters
> - Managing state well is one of the hardest parts of building real apps, especially as they grow.
> - Most confusing bugs come from state being in an unexpected condition: stale, out of sync, or changed by something you didn't expect.
> - Whether a system keeps state or stays [[Stateful vs stateless]] shapes how it scales and how it's designed.

## Example
A shopping cart is a classic piece of state:

```javascript
let cart = [];                 // empty state
cart.push("Coffee mug");       // state changes
cart.push("Notebook");         // state changes again
// cart is now ["Coffee mug", "Notebook"]
```

The cart's contents are the state; every add or remove moves it to a new state.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> EmptyCart
    EmptyCart --> HasItems : add item
    HasItems --> HasItems : add or remove item
    HasItems --> EmptyCart : remove last item
    HasItems --> CheckedOut : checkout
    CheckedOut --> [*]
```

> [!warning] Common pitfalls
> - Letting the same piece of state live in two places, so they drift out of sync.
> - Forgetting to update the screen when the underlying state changes, so the user sees stale data.
> - Holding more state than you need, which makes the program harder to reason about and debug.

## Review
What is state in a program?::The current data a program or component is holding at a given moment, the snapshot of all values that can change as the software runs. #flashcard
Where does most confusing-bug behavior trace back to?::State being in an unexpected condition: stale, out of sync, or changed by something you didn't expect. #flashcard
Why is letting the same piece of state live in two places a pitfall?::The two copies can drift out of sync, causing inconsistent behavior. #flashcard

> [!info]- Learn more
> - [Stateful vs. Stateless: Understanding Key Differences (Splunk)](https://www.splunk.com/en_us/blog/learn/stateful-vs-stateless.html)
> - [Stateful vs Stateless Architecture (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/stateful-vs-stateless-architecture/)

## Connections
prerequisite:: [[Variable]]

## Related concepts
- [[Stateful vs stateless]] — Stateful remembers data between interactions; stateless treats each request fresh with no memory.
- [[Variable]] — A named box that stores a piece of data your program can read and change.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
