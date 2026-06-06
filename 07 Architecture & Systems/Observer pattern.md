---
title: "Observer pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Observer pattern

> [!abstract] In a nutshell
> A pattern where objects subscribe to another object and get notified automatically when it changes.

## What it is
The observer pattern sets up a one-to-many relationship between objects. One object (the "subject") holds some data or state. Other objects (the "observers") care about that data. When the subject changes, it automatically tells every observer, and they each react in their own way.

The key idea is that the subject doesn't need to know what the observers will *do* with the news. It just keeps a list of who's interested and shouts "something changed!" when it does. Observers can join or leave that list at any time.

Think of subscribing to a YouTube channel. The channel (subject) doesn't email each fan individually or know their plans. When it posts a new video, everyone who hit "subscribe" (the observers) gets notified automatically. New subscribers can join, and people can unsubscribe, without the channel changing anything about how it works.

> [!tip] Why it matters
> - Lets parts of a program react to change without constantly checking ("polling") for it.
> - Keeps the subject and observers loosely connected, so you can add or remove observers freely.
> - Powers things like UI event listeners, live data dashboards, and notification systems.

## Example
```javascript
class Subject {
  constructor() { this.observers = []; }
  subscribe(fn) { this.observers.push(fn); }
  notify(data) { this.observers.forEach(fn => fn(data)); }
}

const news = new Subject();
news.subscribe(headline => console.log("Phone:", headline));
news.subscribe(headline => console.log("Email:", headline));
news.notify("Breaking story!");  // both observers run
```
One `notify` call pushes the same update to every subscriber.

## Diagram
```mermaid
sequenceDiagram
    participant Subject
    participant ObserverA
    participant ObserverB
    ObserverA->>Subject: subscribe
    ObserverB->>Subject: subscribe
    Note over Subject: state changes
    Subject->>ObserverA: notify update
    Subject->>ObserverB: notify update
```

> [!warning] Common pitfalls
> - Forgetting to unsubscribe observers can cause memory leaks because the subject keeps holding references.
> - A change that triggers another change can set off surprising chains of notifications.
> - The order observers are notified in is usually not guaranteed, so don't rely on it.

## Review
What relationship does the observer pattern model?::One-to-many: one subject notifies many observers when it changes. #flashcard
Does the subject know what observers do with an update?::No, it just notifies them; each observer decides how to react. #flashcard
What is a common bug when using the observer pattern?::Forgetting to unsubscribe, which can cause memory leaks. #flashcard

## Related concepts
- [[Publish-subscribe]] — a related decoupled messaging pattern, usually with a broker in the middle
- [[Event-driven architecture]] — building systems around events and reactions
- [[Callback]] — a function passed in to be called later, often used by observers
- Loose coupling — the design quality the observer pattern promotes
- [[Design pattern]] — the broader family this belongs to

> [!info]- Learn more
> - [Observer pattern - Wikipedia](https://en.wikipedia.org/wiki/Observer_pattern)
> - [Observer - Refactoring Guru](https://refactoring.guru/design-patterns/observer)
> - [Observer Design Pattern - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/observer-pattern-set-1-introduction/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
