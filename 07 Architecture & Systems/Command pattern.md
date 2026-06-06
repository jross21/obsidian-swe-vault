---
title: "Command pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Command pattern

> [!abstract] In a nutshell
> Wrapping an action and its data as an object, enabling queues, undo, and logging.

## What it is
The command pattern turns a request, such as "save this file" or "delete this row", into a standalone object. That object holds everything needed to perform the action later: which operation to run, what to run it on, and any extra data. Once an action is an object, you can store it, pass it around, queue it, log it, or even reverse it.

This separates the thing that asks for an action (the sender) from the thing that actually does it (the receiver). The sender just holds a command and calls `execute()`; it doesn't need to know any details of how the work gets done. That loose coupling is what unlocks the useful tricks.

Think of a restaurant order ticket. When you order, the waiter writes the request on a ticket and clips it in the kitchen. The ticket is a command: it captures the request as a thing. The cook can work through tickets in a queue, the kitchen can keep a record of them, and a wrong order can be voided. The waiter never has to cook anything.

> [!tip] Why it matters
> - Undo and redo become natural: each command can also know how to reverse itself.
> - Commands can be queued and run later, or scheduled, or batched.
> - You can log every command, giving you a history or an audit trail.
> - It decouples the caller from the worker, so either side can change independently.

## Example
A text editor wraps each action as a command so it can be undone.

```java
interface Command {
    void execute();
    void undo();
}

class BoldCommand implements Command {
    public void execute() { text.applyBold(); }
    public void undo()    { text.removeBold(); }
}

history.run(new BoldCommand());  // executes and records it
history.undo();                  // calls undo() on the last command
```

Because each action is an object with `undo()`, the editor can step backward through history.

## Diagram
```mermaid
sequenceDiagram
    participant Invoker
    participant Command
    participant Receiver
    Invoker->>Command: execute()
    Command->>Receiver: do the real work
    Note over Invoker,Command: command can be queued, logged, or undone
```

> [!warning] Common pitfalls
> - Creating a separate command class for every trivial action, which bloats the codebase.
> - Forgetting to capture all the data a command needs, so it can't run later out of context.
> - Implementing `undo()` incompletely, so reversing an action leaves the system in a wrong state.
> - Confusing the invoker (which triggers commands) with the receiver (which does the work).

## Review
What does the command pattern turn an action into?::A standalone object holding the operation, its target, and any data, so it can be stored, queued, logged, or undone. #flashcard
What capability makes undo possible in this pattern?::Each command can implement an undo() method that reverses its own execute(). #flashcard
What does the command pattern decouple?::The sender (invoker) that requests an action from the receiver that actually performs it. #flashcard

## Related concepts
- [[Queue]] — commands are often placed in a queue to run later
- [[Design pattern]] — the family of reusable solutions this belongs to
- Decoupling — separating sender from receiver is a core benefit
- [[Event sourcing]] — also records actions as a replayable history
- [[Decorator pattern]] — another behavioral way of composing functionality

> [!info]- Learn more
> - [Command (Refactoring Guru)](https://refactoring.guru/design-patterns/command)
> - [Command Design Pattern (SourceMaking)](https://sourcemaking.com/design_patterns/command)
> - [The Command Pattern (PMI Disciplined Agile)](https://www.pmi.org/disciplined-agile/the-design-patterns-repository/the-command-pattern)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
