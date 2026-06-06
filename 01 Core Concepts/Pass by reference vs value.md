---
title: "Pass by reference vs value"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: intermediate
---

# Pass by reference vs value

> [!abstract] In a nutshell
> Whether a function gets a copy of an argument (value) or a handle to the original (reference).

## What it is
When you call a function and hand it some data, the language has to decide *what* the function actually receives. With **pass by value**, the function gets its own private copy. Scribbling on that copy leaves the caller's original untouched. With **pass by reference**, the function gets a handle pointing at the caller's original, so changes it makes are visible back in the caller.

This distinction matters because it decides whether a function can quietly change your data behind your back, and how much work it takes to pass big objects around. Copying a huge structure by value can be slow; passing a reference avoids the copy but exposes the original to modification.

Picture sharing a document. Pass by value is emailing a *photocopy* — your friend can mark it up freely, but your copy stays clean. Pass by reference is sharing the *live online doc* — whatever they edit, you see, because you're both pointing at the same file.

> [!tip] Why it matters
> - Determines whether a function can modify the caller's data.
> - Affects performance: copying large objects by value is expensive; references avoid the copy.
> - Explains surprising bugs where one part of a program changes data another part relied on.
> - Helps you reason about Mutability vs immutability and shared state.

## Example
```c
void addOneCopy(int x)  { x = x + 1; }   // pass by value
void addOneRef(int *x)  { *x = *x + 1; } // pass by reference (pointer)

int n = 5;
addOneCopy(n);   // n is still 5  (copy was changed)
addOneRef(&n);   // n is now 6   (original was changed)
```
The first function edits a private copy; the second follows a pointer to the original and changes it for real.

## Diagram
```mermaid
flowchart TD
    A[Caller variable] -->|pass by value| B[Function gets a COPY]
    A -->|pass by reference| C[Function gets a HANDLE to original]
    B --> D[Changes stay local]
    C --> E[Changes affect the original]
```

> [!warning] Common pitfalls
> - Assuming a language is "pass by reference" when it actually passes references *by value* (Java, JavaScript, Python work this way).
> - Reassigning a reference parameter and expecting the caller to see it — usually only mutating the pointed-to data is visible.
> - Accidentally mutating shared data passed by reference, causing spooky action at a distance.
> - Copying large objects by value in a hot loop and wondering why performance tanks.

## Review
With pass by value, do changes inside the function affect the caller?::No — the function works on its own copy, so the caller's original is unchanged. #flashcard
What is the main risk of passing by reference?::The function can modify the caller's original data, which can cause unexpected side effects. #flashcard

## Related concepts
- Mutability vs immutability — whether passed data can be changed at all.
- [[Pointer]] — the low-level mechanism behind passing by reference.
- [[Ownership and borrowing]] — Rust's safe, checked take on references.
- [[Side effect]] — what happens when a function mutates shared data.
- [[Variable]] — the named storage being passed in the first place.

> [!info]- Learn more
> - [Pass by value vs. pass by reference - Educative](https://www.educative.io/answers/pass-by-value-vs-pass-by-reference)
> - [Call by Value vs Call by Reference in C - GeeksforGeeks](https://www.geeksforgeeks.org/c/difference-between-call-by-value-and-call-by-reference/)
> - [Java is Pass by Value, Not Pass by Reference - DigitalOcean](https://www.digitalocean.com/community/tutorials/java-is-pass-by-value-and-not-pass-by-reference)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
