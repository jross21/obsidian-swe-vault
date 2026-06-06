---
title: "Iterator"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: intermediate
---

# Iterator

> [!abstract] In a nutshell
> An object that lets you step through the items of a collection one at a time.

## What it is
An iterator is a small helper that knows how to walk through a collection — a [[List]], a [[Set (data structure)|Set]], a tree, whatever — handing you one item per step. You ask it "is there a next item?" and "what's the next item?", and it keeps track of where you are so you don't have to.

The clever part is that the iterator hides *how* the collection is stored. You loop the same way whether the items live in an array, a linked list, or a database cursor. The collection's internal layout stays its own business; you just keep asking for the next thing.

Imagine a TV remote's channel-up button. You press it and get the next channel without knowing how channels are stored inside the TV. You don't need the full channel list — you just keep moving forward one step at a time. An iterator is that "next" button for any collection.

> [!tip] Why it matters
> - Lets you loop over very different collections with the same, simple code.
> - Hides storage details, so a collection can change internally without breaking your loops.
> - Enables lazy, one-at-a-time processing of huge or even infinite sequences.
> - Underpins `for...of`, `for...in`, generators, and most language loop syntax.

## Example
```python
nums = [10, 20, 30]
it = iter(nums)        # get an iterator over the list

print(next(it))        # 10
print(next(it))        # 20
print(next(it))        # 30
# next(it) now raises StopIteration -> "no more items"
```
`iter()` creates the iterator; each `next()` advances one step and returns the current item. A normal `for` loop does this for you automatically.

## Diagram
```mermaid
sequenceDiagram
    participant C as Your code
    participant I as Iterator
    C->>I: hasNext?
    I-->>C: true
    C->>I: next()
    I-->>C: item 1
    C->>I: hasNext?
    I-->>C: true
    C->>I: next()
    I-->>C: item 2
    C->>I: hasNext?
    I-->>C: false
```

> [!warning] Common pitfalls
> - Modifying a collection while iterating it — many languages throw an error or behave unpredictably.
> - Assuming an iterator can be reused or rewound; most are one-way and exhaust after a single pass.
> - Confusing the iterator (the cursor) with the iterable (the collection it walks).
> - Calling `next()` past the end without handling the "no more items" signal.

## Review
What two questions does an iterator answer?::Is there a next item, and what is the next item. #flashcard
Why are iterators useful across different collections?::They hide how items are stored, so the same loop code works for arrays, lists, trees, and more. #flashcard

## Related concepts
- [[List]] — an ordered collection commonly walked with an iterator.
- Generator — a special function that produces an iterator lazily.
- Lazy evaluation — computing items only as the iterator requests them.
- [[Design pattern]] — Iterator is one of the classic behavioral patterns.
- For loop — loop syntax that drives an iterator behind the scenes.

> [!info]- Learn more
> - [Iterator - Refactoring.Guru](https://refactoring.guru/design-patterns/iterator)
> - [Iterator Design Pattern - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/iterator-pattern/)
> - [What Is a Socket? / Iterator basics - Oracle Java Tutorials](https://docs.oracle.com/javase/tutorial/collections/interfaces/collection.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
