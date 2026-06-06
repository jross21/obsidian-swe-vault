---
title: "Exception / error handling"
aliases: ["error handling", "Exception / error handling"]
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Exception

> [!abstract] In a nutshell
> A controlled way for code to signal and respond to problems instead of simply crashing.

## What it is
An exception is what happens when your code hits a problem it can't handle on the spot: a file that doesn't exist, a network that's down, a division by zero. Instead of silently doing the wrong thing, the code "raises" (or "throws") an exception, a signal that says "something went wrong here." Error handling is the code you write to catch that signal and decide what to do about it.

Without error handling, an exception usually crashes the whole program. With it, you can catch the problem, log it, show the user a friendly message, or retry, and keep running. This is what lets software fail gracefully rather than falling over.

Think of a smoke alarm in your house. When it detects a problem, it doesn't quietly let the house burn; it raises a loud, clear signal. You then respond: check the stove, open a window, or call for help. The alarm is the exception; your reaction is the error handling.

> [!tip] Why it matters
> - It lets programs fail gracefully and recover instead of crashing in front of the user.
> - It separates the "normal" path of your code from the "what if something breaks" path, keeping both clearer.
> - It turns a vague [[Bug]] or crash into a specific, traceable problem you can act on.

## Example
Wrapping risky code in a try/except so a bad input doesn't crash everything:

```python
try:
    age = int(user_input)        # might fail if input isn't a number
except ValueError:
    print("Please enter a valid number.")
```

If the conversion fails, the program calmly shows a message instead of crashing.

> [!warning] Common pitfalls
> - Catching every exception and doing nothing (swallowing errors), which hides real [[Bug]] problems.
> - Using exceptions for ordinary control flow instead of genuine error conditions.
> - Catching too broadly, so you accidentally hide errors you actually wanted to know about.

## Review
What is the difference between an exception and error handling?::An exception is the signal raised when code hits a problem it can't handle; error handling is the code you write to catch that signal and decide what to do. #flashcard
What does error handling let a program do instead of crashing?::Catch the problem, log it, show a friendly message, or retry, so the software fails gracefully and keeps running. #flashcard
Why is catching every exception and doing nothing (swallowing errors) a pitfall?::It hides real bugs, so problems silently go undetected instead of being acted on. #flashcard

> [!info]- Learn more
> - [try...catch - JavaScript (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
> - [Java Exception Handling (GeeksforGeeks)](https://www.geeksforgeeks.org/java/exceptions-in-java/)

## Related concepts
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[Try]]
- [[Edge case]] — An unusual or extreme input that can break otherwise-working code.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
