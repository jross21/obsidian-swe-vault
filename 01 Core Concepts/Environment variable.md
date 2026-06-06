---
title: "Environment variable"
aliases: []
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: beginner
---

# Environment variable

> [!abstract] In a nutshell
> A value stored outside your code that your program reads at runtime, often for config or secrets.

## What it is
An environment variable is a named value that lives in the surrounding system — the "environment" your program runs in — rather than inside the program's own code. When the program starts, it reads these values to learn things like where its database is, or what secret key to use. They're set up before the program runs and handed to it on startup.

Think of it like a recipe that says "preheat oven to the temperature on the sticky note." The recipe (your code) stays the same, but the sticky note (the environment variable) can say 350°F at home and 400°F at a friend's house. Same recipe, different settings, depending on where you're cooking.

This separation is powerful: the exact same code can behave differently on your laptop, on a test server, and in production, simply because each place provides different environment variables.

> [!tip] Why it matters
> - It keeps [[Secrets|secrets]] like passwords and API keys out of your source code, so they don't end up in a [[Repository]] for anyone to find.
> - It lets one codebase run unchanged across different environments by swapping out [[Config|configuration]] values.
> - It's a core principle of the [[Twelve-factor]] app methodology for building portable, maintainable software.

## Example
```bash
DATABASE_URL="postgres://localhost/myapp"
API_KEY="sk-live-abc123"
```
The program reads these at startup. In production, the same variables would point to a real database and a real key — but the code never changes.

> [!warning] Common pitfalls
> - Accidentally committing a `.env` file full of secrets to version control. Add it to `.gitignore`.
> - Forgetting to set a required variable, causing the program to crash or misbehave on startup.
> - Assuming environment variables are encrypted. They're plain values — anyone with access to the running machine can usually read them.

## Review
What is an environment variable?::A named value stored in the system surrounding your program rather than in its code, read at startup to configure behavior such as database location or secret keys. #flashcard
Why do environment variables help keep code portable and secure?::The same code runs unchanged across laptop, test, and production by swapping config values, and they keep secrets like API keys out of source control. #flashcard
Why is it wrong to assume environment variables are encrypted?::They are plain values — anyone with access to the running machine can usually read them. #flashcard

> [!info]- Learn more
> - [The Twelve-Factor App: Config (12factor.net)](https://12factor.net/config)

## Related concepts
- [[Config]]
- [[Secrets]]
- [[Twelve-factor]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
