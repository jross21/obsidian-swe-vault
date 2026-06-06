---
title: "Try"
aliases: ["Try/catch"]
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Try

> [!abstract] In a nutshell
> A `try` block wraps code that might fail so that, if an error happens, the program jumps to a `catch` block and handles it instead of crashing.

## What it is
Some operations can fail at runtime — dividing by zero, opening a missing file, parsing bad data. A `try` block lets you mark a section of code as "attempt this, it might go wrong." If everything works, the program runs normally. If an error (an [[Exception]]) is thrown inside the `try`, execution immediately jumps to a paired `catch` block, where you decide what to do about it.

Many languages add a `finally` block too, which always runs afterward — whether or not there was an error — making it perfect for cleanup like closing files. Together, try/catch/finally lets you separate the normal path of your code from the error-handling path, keeping both readable.

Think of a tightrope walker with a safety net. They *try* the walk; if they fall, the net (`catch`) keeps the show from ending in disaster, and either way the crew packs up the equipment afterward (`finally`).

> [!tip] Why it matters
> - It prevents a single error from crashing your entire program.
> - It lets you respond to failures sensibly — retry, show a friendly message, log it.
> - It separates "what I want to do" from "what to do if it breaks," keeping code clear.

## Example
```javascript
try {
  const data = JSON.parse(userInput);  // might fail on bad input
  console.log(data.name);
} catch (error) {
  console.log("Couldn't read that:", error.message); // handle the failure
} finally {
  console.log("Done processing.");      // always runs
}
```
If parsing fails, control jumps to `catch` with a friendly message; `finally` runs no matter what.

## Diagram
```mermaid
flowchart TD
    A[Enter try block] --> B{Error thrown?}
    B -->|No| C[Finish try]
    B -->|Yes| D[Jump to catch block]
    C --> E[Run finally]
    D --> E
    E --> F[Continue program]
```

> [!warning] Common pitfalls
> - Catching an error and doing nothing ("swallowing" it) hides bugs — at least log it.
> - Wrapping huge blocks in one `try` makes it unclear which line actually failed.
> - `try/catch` only catches synchronous errors; async failures need [[Promise|promise]] handling or `await` inside the try.

## Review
What happens when an error is thrown inside a try block?::Execution jumps to the matching catch block to handle it. #flashcard
What is the finally block for?::Code that should always run, error or not, like cleanup. #flashcard

## Related concepts
- [[Exception]] — the error object that a try block catches.
- [[Stack trace]] — the trail a caught exception carries with it.
- [[Defensive coding]] — try/catch is a core defensive technique.
- Async await — used with try/catch to handle asynchronous errors.

> [!info]- Learn more
> - [try...catch - JavaScript - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
> - [Java try...catch (With Examples) - Programiz](https://www.programiz.com/java-programming/try-catch)
> - [Error handling, try...catch - javascript.info](https://javascript.info/try-catch)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
