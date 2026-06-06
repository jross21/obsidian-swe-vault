---
title: "C++"
aliases: []
tags: ["programming-languages/systems", "type/language"]
category: "Programming Languages"
sub-category: "Systems"
status: new
level: intermediate
---

# C++

> [!abstract] In a nutshell
> C with object-oriented and high-level features; fast and powerful.

## What it is
C++ takes everything that makes [[C (Programming)|C]] fast and close to the hardware, and adds higher-level features on top — most notably [[Object-oriented programming]], which lets you organize code into objects that bundle data and behavior. The result is a language that can be as low-level and fast as C when you need it, but also lets you build large, well-structured programs.

Like C, it gives you direct control over [[Memory management]] and [[Pointer|pointers]], so you can squeeze out maximum [[Performance]]. But it also offers richer tools — classes, templates, and a large standard library — so you don't have to build everything from scratch.

Think of C++ as a race car you can also drive on the street. It has the raw power and hands-on control of a pure racing machine (C), but with added comfort and features that make it practical for bigger, everyday jobs.

> [!tip] Why it matters
> - It's used where speed and control are critical: game engines, real-time systems, and high-frequency trading.
> - It powers much of the software behind graphics, simulations, and performance-heavy applications.
> - It lets you balance low-level efficiency with high-level structure in a single codebase.

## Example
```cpp
#include <iostream>

int main() {
    std::cout << "Hello, world!" << std::endl;
    return 0;
}
```
This prints a greeting using C++'s standard library — note it builds on C's style but adds its own higher-level conveniences.

> [!warning] Common pitfalls
> - It's a huge, complex language; trying to learn every feature at once overwhelms beginners — focus on a useful subset.
> - Like C, manual memory handling can cause leaks and crashes; modern C++ offers smart pointers to help, so learn them.
> - Cryptic error messages (especially from templates) are notorious; don't panic, read from the top down.

## Review
What does C++ add on top of C?::Higher-level features like object-oriented programming, classes, templates, and a large standard library, while keeping C's speed and low-level control. #flashcard
What modern C++ feature helps avoid the manual-memory leaks and crashes inherited from C?::Smart pointers, which manage memory automatically so you don't have to free it by hand. #flashcard
Why is trying to learn every C++ feature at once a common beginner mistake?::C++ is a huge, complex language; it's better to focus on a useful subset rather than master everything immediately. #flashcard

> [!info]- Learn more
> - [C++ reference - cppreference.com](https://cppreference.com/cpp)
> - [Templates - cppreference.com](https://en.cppreference.com/cpp/language/templates)

## Related concepts
- [[C (Programming)]] — A low-level, fast language giving fine control over memory and hardware.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.
- [[Pointer]] — A value that points to where data lives in memory rather than holding the data itself.
- [[Performance]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
