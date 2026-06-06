---
title: "Fuzz testing"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Fuzz testing

> [!abstract] In a nutshell
> Feeding random or malformed input to a program to uncover crashes and security holes.

## What it is
Fuzz testing (or "fuzzing") is an automated way to test software by throwing huge amounts of unexpected, random, or deliberately broken input at it and watching what breaks. Instead of carefully crafting a few inputs you think the program should handle, you let a tool generate thousands or millions of weird inputs and look for the ones that make the program crash, hang, or behave strangely.

The idea is that real-world input is messy. Users paste garbage into forms, attackers send malformed network packets, and files get corrupted. A program that only works on tidy, expected input is fragile. Fuzzing finds the rough edges before someone else does.

Think of it like stress-testing a door by having a crowd of toddlers push, kick, lick, and slam it in every random way imaginable. A careful adult tester might open and close it normally and call it good. The toddlers will find the loose hinge, the pinch point, and the spot where the handle falls off.

> [!tip] Why it matters
> - Finds bugs and security vulnerabilities (buffer overflows, crashes, injection flaws) that humans rarely think to test for.
> - Runs unattended for hours or days, exploring far more input combinations than a person could.
> - Widely used to harden anything that parses untrusted input: file formats, network protocols, browsers, and APIs.
> - Many serious real-world security holes were first discovered by fuzzers.

## Example
A simple Python harness with the `atheris` fuzzer testing a function that parses input:

```python
import atheris
import sys

def parse(data):
    # Imagine a buggy parser that crashes on certain bytes
    return int(data)  # raises on non-numeric input

def test_one_input(data):
    try:
        parse(data)
    except ValueError:
        pass  # expected; ignore

atheris.Setup(sys.argv, test_one_input)
atheris.Fuzz()
```

The fuzzer keeps generating random byte strings, feeding them to `parse`, and flags any input that causes an *unexpected* crash.

## Diagram
```mermaid
flowchart LR
    A[Fuzzer generates random or mutated input] --> B[Feed input to program]
    B --> C{Crash, hang, or leak?}
    C -->|Yes| D[Save the input as a bug report]
    C -->|No| A
    D --> A
```

> [!warning] Common pitfalls
> - Treating "no crashes found" as "no bugs" — fuzzing reduces risk but never proves safety.
> - Forgetting that a fuzzer needs a way to detect failures; without sanitizers or assertions it may miss silent corruption.
> - Letting expected errors (like rejecting bad input) count as failures, drowning real bugs in noise.
> - Fuzzing only with random bytes when smart, format-aware ("structured") fuzzing would reach far more code.

## Review
What is fuzz testing?::Automatically feeding random or malformed input to a program to find crashes and security holes. #flashcard
What kinds of bugs is fuzzing especially good at finding?::Crashes, memory errors like buffer overflows, and security vulnerabilities triggered by unexpected input. #flashcard
Does fuzzing prove a program is bug-free?::No — it can find bugs but never guarantees their absence. #flashcard

## Related concepts
- [[Property-based testing]] — also tests with generated inputs, but checks logical properties rather than just crashes.
- Unit testing — hand-written tests for specific cases; fuzzing complements them.
- [[Test pyramid]] — fuzzing is a specialized layer beyond the usual test tiers.
- Buffer overflow — a classic vulnerability fuzzers excel at uncovering.

> [!info]- Learn more
> - [What is fuzz testing? (GitLab)](https://about.gitlab.com/topics/devsecops/what-is-fuzz-testing/)
> - [What is Fuzzing (Fuzz Testing)? (Imperva)](https://www.imperva.com/learn/application-security/fuzzing-fuzz-testing/)
> - [What is fuzzing and fuzz testing? (GitHub)](https://github.com/resources/articles/what-is-fuzz-testing)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
