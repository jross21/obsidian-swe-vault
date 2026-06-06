---
title: "Linked list"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Linked list

> [!abstract] In a nutshell
> A chain of nodes where each node holds a value and a pointer to the next node.

## What it is
A linked list is a sequence of small containers called **nodes**. Each node holds two things: a piece of data, and a **pointer** (a reference) telling you where the next node lives. Follow the pointers one by one and you walk the whole list, from the first node (the **head**) to the last node, which points to nothing.

The big difference from an [[Array]] is that the nodes don't have to sit next to each other in memory. They can be scattered all over, held together only by the pointers between them.

Think of a treasure hunt. Each clue tells you where to find the next clue. You don't know where all the clues are at once; you just follow them in order. The first clue is the head, and the last clue says "the hunt is over." That chain of "go here next" notes is exactly how a linked list works.

> [!tip] Why it matters
> - **Cheap inserts and deletes**: to add or remove an item in the middle, you just rewire a couple of pointers instead of shifting everything over like an array.
> - **Grows on demand**: it allocates memory node by node, so you don't need to know the size in advance.
> - It's the backbone of other structures, like some [[Stack]] and [[Queue]] implementations.

## Example
```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None      # pointer to the next node

# Build:  "a" -> "b" -> "c" -> None
head = Node("a")
head.next = Node("b")
head.next.next = Node("c")

# Walk the list
node = head
while node:
    print(node.value)
    node = node.next          # follow the pointer
```
Starting at the head, we hop from node to node by following `next` until it runs out.

## Diagram
```mermaid
flowchart LR
    Head["head"] --> A["a | next"]
    A --> B["b | next"]
    B --> C["c | next"]
    C --> Null["null"]
```

> [!warning] Common pitfalls
> - **No instant lookup**: to reach the 5th item you must walk from the head; there is no jumping straight to an index like with an [[Array]]. That makes random access O(n).
> - **Losing the head**: if you overwrite the head pointer without saving it, you lose access to the whole list.
> - **Broken links**: when inserting or deleting, rewire pointers in the right order or you can drop or orphan nodes.
> - **Extra memory**: every node carries a pointer alongside its data, so a linked list uses more memory than a packed array.

## Review
What two things does each node in a linked list store?::Its data value and a pointer to the next node. #flashcard
Why is inserting into the middle of a linked list cheaper than into an array?::You only rewire a few pointers instead of shifting all the later elements. #flashcard
What is the downside of a linked list compared to an array?::No fast random access — you must walk from the head, which is O(n). #flashcard

## Connections
prerequisite:: [[Array]], [[Stack]], [[Queue]]
contrast:: [[Array]]

## Related concepts
- [[Array]] — the contiguous alternative with fast index access but slower mid-list edits.
- [[Stack]] — can be implemented on top of a linked list.
- [[Queue]] — also commonly backed by a linked list.
- [[Pointer]] — the reference each node uses to find the next one.
- [[Big O notation]] — explains the speed trade-offs of list operations.

> [!info]- Learn more
> - [Linked List Data Structure - Programiz](https://www.programiz.com/dsa/linked-list)
> - [Linked List Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/linked-list-data-structure/)
> - [Linked list - Wikipedia](https://en.wikipedia.org/wiki/Linked_list)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
