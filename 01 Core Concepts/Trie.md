---
title: "Trie"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Trie

> [!abstract] In a nutshell
> A tree of characters used to store and search words efficiently, like an autocomplete dictionary.

## What it is
A trie (often pronounced "try") is a [[Tree]] built out of characters. Instead of storing whole words in each node, it stores one letter per node, and you spell out a word by walking down a path from the root. Words that begin the same way share the same starting path, so "car", "card", and "care" all reuse the branch `c -> a -> r`.

Each node marks whether the path so far forms a complete word. This makes a trie brilliant at answering "what words start with these letters?" — you just follow the prefix and then collect everything below.

Think of an old-fashioned index in the back of a book, but nested. To find words starting with "ca", you flip to the "c" section, then the "a" sub-section, and every entry there shares that prefix. A trie organizes words in exactly that prefix-by-prefix way.

> [!tip] Why it matters
> - **Autocomplete and suggestions**: type a few letters and a trie instantly lists matching words.
> - **Spell checkers and dictionaries**: fast to check whether a word exists.
> - **Prefix searches**: finding all entries that start with a given string is its superpower.
> - **Speed**: looking up a word takes time proportional to the word's length, not the size of the dictionary.

## Example
```text
Storing: "cat", "car", "card"

        (root)
          |
          c
          |
          a
         / \
        t*  r*       (* = end of a word)
            |
            d*
```
Typing "ca" walks to the `a` node; everything below it ("cat", "car", "card") is a suggestion.

## Diagram
```mermaid
flowchart TB
    Root["root"] --> C["c"]
    C --> A["a"]
    A --> T["t end"]
    A --> R["r end"]
    R --> D["d end"]
```

> [!warning] Common pitfalls
> - **High memory use**: a trie can use a lot of memory because many nodes hold just one character with several child pointers each.
> - **Forgetting the end-of-word marker**: without flagging which nodes complete a word, you can't tell "car" from the prefix of "card".
> - **Overusing it for exact lookups**: if you only ever check for whole-word matches, a Hash table is usually simpler and lighter. Tries shine for prefix queries.
> - **Case and character sets**: mixing uppercase, lowercase, and symbols without a plan leads to mismatched paths.

## Review
What does each node in a trie typically represent?::A single character; a path from the root spells out a word or prefix. #flashcard
What kind of query is a trie especially good at?::Prefix searches — finding all words that start with given letters (like autocomplete). #flashcard
Why does each node need an end-of-word marker?::To distinguish a complete word from a prefix of a longer word. #flashcard

## Related concepts
- [[Tree]] — the general structure a trie specializes for strings.
- [[Binary tree]] — a different tree shape limited to two children per node.
- Hash table — better for exact-match lookups than prefix searches.
- [[String]] — the data tries are built to store and search.
- [[Big O notation]] — explains why lookup depends on word length, not dictionary size.

> [!info]- Learn more
> - [Trie Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-trie-data-structure-and-algorithm-tutorials/)
> - [Trie Data Structure: Complete Guide to Prefix Trees - Codecademy](https://www.codecademy.com/article/trie-data-structure-complete-guide-to-prefix-trees)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
