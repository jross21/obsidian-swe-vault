---
title: "Unity"
aliases: []
tags: ["programming-languages/more-concepts", "type/language", "topic/testing"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Unity

> [!abstract] In a nutshell
> Unity is a tiny, portable unit-testing framework for the C programming language, popular for testing embedded and microcontroller code.

## What it is
Unity (from the ThrowTheSwitch project) is a lightweight framework that helps you write unit tests for code written in [[C]]. It is famously small — essentially one C file and a couple of header files — and written in pure portable C, so it runs everywhere from tiny 8-bit microcontrollers to full 64-bit machines. That portability is why it is a favorite in the embedded-systems world.

The core of Unity is a collection of assertion macros: short statements that check whether your code did what you expected. For example, `TEST_ASSERT_EQUAL_INT(expected, actual)` checks two integers match and reports a clear error if they do not. You write small test functions, link them together with the code under test, and run the resulting program; Unity reports which tests passed and which failed.

Think of Unity as a checklist machine for your C functions. You hand it a list of "I expect this input to give that output" statements, it runs every one, and it tells you exactly which expectations held and which broke — so you catch bugs before they reach hardware. (Note: this Unity is unrelated to the Unity game engine, which shares the name.)

> [!tip] Why it matters
> - Brings automated testing to C, including resource-constrained embedded targets where most frameworks are too heavy.
> - Being a single small file makes it trivial to drop into almost any C project or toolchain.
> - Works with many compilers — GCC, Clang, IAR, Microchip, MSVC — so it fits diverse hardware projects.

## Example
```c
#include "unity.h"

void test_addition_works(void) {
    TEST_ASSERT_EQUAL_INT(4, 2 + 2);
}

int main(void) {
    UNITY_BEGIN();
    RUN_TEST(test_addition_works);
    return UNITY_END();
}
```
The `TEST_ASSERT_EQUAL_INT` macro checks that `2 + 2` equals `4`; Unity prints a pass or a clear failure message.

## Diagram
```mermaid
flowchart LR
    A[Code under test] --> B[Link with Unity test file]
    B --> C[Build test executable]
    C --> D[Run tests]
    D --> E[Pass and fail report]
```

> [!warning] Common pitfalls
> - Confusing this Unity (C unit-testing framework) with the Unity game engine — totally different tools.
> - Forgetting to register a test with `RUN_TEST`, so it silently never runs.
> - Picking the wrong assertion macro for the data type, giving confusing failure output.

## Review
What is Unity (ThrowTheSwitch)?::A small, portable unit-testing framework for the C language. #flashcard
Why is Unity popular for embedded development?::It is tiny and pure portable C, so it runs even on small microcontrollers. #flashcard
What does a Unity assertion macro do?::Checks whether actual output matches expected output and reports a clear pass or fail. #flashcard

## Related concepts
- Unit Testing — the practice Unity is built to support.
- [[C]] — the language Unity tests.
- [[Test-Driven Development]] — a workflow that relies on frameworks like Unity.
- Assertion — the core building block of a Unity test.
- Embedded Systems — a domain where Unity is especially popular.

> [!info]- Learn more
> - [Unity — Throw The Switch (official)](https://www.throwtheswitch.org/unity)
> - [ThrowTheSwitch/Unity on GitHub](https://github.com/ThrowTheSwitch/Unity)
> - [Unity Getting Started Guide](https://github.com/ThrowTheSwitch/Unity/blob/master/docs/UnityGettingStartedGuide.md)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
