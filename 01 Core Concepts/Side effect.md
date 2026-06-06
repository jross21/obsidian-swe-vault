---
title: "Side effect"
aliases: []
tags: ["core-concepts/paradigms", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Paradigms"
status: new
level: intermediate
---

# Side effect

> [!abstract] In a nutshell
> Anything a function does beyond returning a value, like writing a file or changing a global variable.

## What it is
When a function runs, the obvious thing it does is take some input and hand back a result. A side effect is anything else it does on top of that — any way it reaches out and touches the world beyond its own little bubble. Writing to a file, saving to a database, printing to the screen, sending a network request, or changing a global [[Variable]] are all side effects.

Side effects aren't bad; in fact a program with zero side effects would be useless, because saving data and showing things on screen are how software does anything visible. The catch is that side effects make code harder to test and predict, because the function's behavior now depends on, and changes, the outside world. A function with a side effect might behave differently depending on what's already in the database or whether a file exists.

Think of a [[Pure function]] as a person who only answers questions. A function with a side effect is a person who answers your question but also rearranges your furniture on the way out. The answer might be the same, but now there are consequences in the room.

> [!tip] Why it matters
> - Side effects make code harder to test, since you have to set up and check the outside world.
> - Managing and isolating them is key to clean, maintainable design.
> - Understanding them clarifies why [[Pure function]]s and [[Functional programming]] are valued.

## Example
```javascript
let total = 0;
function addToTotal(x) {
  total += x;          // side effect: changes a variable outside the function
  console.log(total);  // side effect: prints to the screen
  return total;
}
```
This function changes `total` and prints, so calling it twice with the same input doesn't give the same result.

> [!warning] Common pitfalls
> - Hiding side effects deep inside code where callers don't expect them.
> - Mixing lots of side effects with core logic, making the whole thing hard to test.
> - Thinking side effects are always bad — they're necessary; the goal is to contain them, not avoid them entirely.

## Review
What is a side effect in terms of what a function does?::Anything a function does beyond returning a value — like writing a file, hitting a database, printing, or changing a global variable. #flashcard
Why would a program with zero side effects be useless?::Saving data and showing things on screen are themselves side effects; without them, software couldn't do anything visible. #flashcard
Why do side effects make code harder to test and predict?::A function's behavior then depends on, and changes, the outside world, so it can behave differently across runs. #flashcard

> [!info]- Learn more
> - [Side effect (computer science) - Wikipedia](https://en.wikipedia.org/wiki/Side_effect_(computer_science))
> - [What are Side-Effects in Programming? (Medium)](https://medium.com/nerd-for-tech/what-are-side-effects-in-programming-51f7ef340f98)

## Connections
prerequisite:: [[Pure function]]

## Related concepts
- [[Pure function]] — A function that always gives the same output for the same input and changes nothing outside itself.
- [[State]] — The current data a program or component holds at a moment in time.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
