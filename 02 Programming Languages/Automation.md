---
title: "Automation"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Automation

> [!abstract] In a nutshell
> Using software to do repetitive tasks automatically, with little or no human effort.

## What it is
Automation means setting up software (or machines) to carry out tasks on their own, so a person does not have to do them by hand each time. In software, this usually means writing a Script or configuring a tool that performs a sequence of steps whenever it is told to, or whenever a certain condition is met.

Most automation works on a simple idea: a *trigger* starts a *workflow* of *actions*. For example, "when a new file arrives (trigger), copy it to backup and send a notification (actions)." Once it is set up, it runs the same way every time without you watching over it.

Think of a home thermostat. You set the rule once ("keep the room at 21 degrees"), and from then on it turns the heat on and off by itself. Automation is that same idea applied to digital work: define the rule once, and let the system handle the repetition.

> [!tip] Why it matters
> - Saves time by removing tedious, repetitive manual work.
> - Reduces human error, since the computer does the same steps the same way every time.
> - Frees people to focus on creative or judgment-heavy work.
> - It is central to modern software practices like [[CI/CD]] and [[Testing]], where builds and tests run automatically.

## Example
Instead of manually running tests every time you change your code, you write a rule so they run automatically on each save or upload:

```bash
# A simple automation: run the test suite, and if it passes, deploy
npm test && npm run deploy
```

Set this to run whenever new code is pushed, and the whole check-and-ship process happens on its own.

## Diagram
```mermaid
flowchart LR
    A[Trigger: new code pushed] --> B[Run automated tests]
    B --> C{Tests pass?}
    C -->|Yes| D[Deploy automatically]
    C -->|No| E[Notify the developer]
```

> [!warning] Common pitfalls
> - Automating a broken or poorly understood process just makes mistakes happen faster.
> - Setting up automation and then never checking it; silent failures can go unnoticed.
> - Over-automating rare or one-off tasks, where the setup costs more than it saves.
> - Forgetting that automation still needs maintenance as the underlying tools change.

## Review
What is automation in software?::Using software to perform repetitive tasks automatically with little or no human effort. #flashcard
What three parts make up a typical automated workflow?::A trigger, the actions it runs, and the workflow that connects them. #flashcard
Name one major risk of automating a process.::Automating a flawed process just makes its mistakes happen faster, and silent failures can go unnoticed. #flashcard

## Related concepts
- Script — a small program often used to automate tasks
- [[CI/CD]] — automating the building, testing, and shipping of software
- [[Testing]] — frequently run automatically as part of automation
- Workflow — the sequence of steps automation carries out
- [[DevOps]] — a practice that relies heavily on automation

> [!info]- Learn more
> - [What Is Automation? (IBM)](https://www.ibm.com/think/topics/automation)
> - [What is Automation? (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/what-is-automation/)
> - [Automation on Wikipedia](https://en.wikipedia.org/wiki/Automation)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
