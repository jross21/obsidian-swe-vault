---
title: "Stack trace"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Stack trace

> [!abstract] In a nutshell
> A stack trace is the list of function calls that led up to an error, showing exactly where a program broke and the path it took to get there.

## What it is
When a program runs, functions call other functions, which call still others, stacking up like a tower. When something goes wrong, the language captures a snapshot of that tower — which function failed, who called it, who called *that*, all the way back to the start. That snapshot is the stack trace.

You read a stack trace from the top down. The very top line is usually where the error actually happened. Each line below it shows the function that called the line above, often with the file name and line number. It also includes the error type and a short message explaining what went wrong.

Think of a stack trace as a breadcrumb trail through a forest. When you hit a dead end, you can follow the breadcrumbs backward to see every turn you took to get there — making it far easier to figure out where things went off course.

> [!tip] Why it matters
> - It's the single most useful clue when [[Debugging]] — it points straight at the failing line.
> - It shows the *path* to the error, not just the spot, which often reveals the real cause.
> - Error-tracking tools collect stack traces from real users so teams can fix crashes they never saw happen.

## Example
```text
Traceback (most recent call last):
  File "app.py", line 12, in <module>
    main()
  File "app.py", line 8, in main
    print(total / count)
ZeroDivisionError: division by zero
```
Read top to bottom: `main()` was called, which ran line 8, where dividing by zero failed — the last line names the exact error.

## Diagram
```mermaid
flowchart TD
    A[main called] --> B[main calls divide]
    B --> C[divide hits error]
    C --> D[Stack trace captured]
    D --> E[Top: where it broke]
    D --> F[Below: who called whom]
```

> [!warning] Common pitfalls
> - Reading it bottom-up and getting confused — in most languages the error is at the top.
> - Panicking at the wall of text instead of focusing on the first line from *your* code.
> - Lines from libraries are often noise; look for file names you recognize.

## Review
Where in a typical stack trace is the line that caused the error?::Usually at the very top. #flashcard
What does a stack trace show besides the error itself?::The chain of function calls that led up to the error. #flashcard

## Related concepts
- [[Debugging]] — stack traces are a primary debugging tool.
- Call stack — the structure a stack trace is a snapshot of.
- [[Exception]] — an error that typically produces a stack trace.
- [[Try]] — catching exceptions lets you inspect or log their traces.

> [!info]- Learn more
> - [Stack trace - Wikipedia](https://en.wikipedia.org/wiki/Stack_trace)
> - [Java Stack Trace: How to Read and Understand - Twilio](https://www.twilio.com/en-us/blog/developers/tutorials/building-blocks/how-to-read-and-understand-a-java-stacktrace)
> - [What Is a Stack Trace? - Huntress](https://www.huntress.com/cybersecurity-101/topic/stack-trace-explained)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
