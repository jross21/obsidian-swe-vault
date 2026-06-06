---
title: "Property-based testing"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Property-based testing

> [!abstract] In a nutshell
> Testing that a property holds for many auto-generated inputs, instead of a few hand-picked cases.

## What it is
Most tests are "example-based": you pick a specific input, say what the answer should be, and check it. Property-based testing flips this around. Instead of listing examples, you describe a *rule* (a "property") that should always be true, and a tool generates hundreds of random inputs to try to break that rule.

A property is something general that holds for any valid input. For example, "if you sort a list and then sort it again, you get the same list," or "reversing a list twice gives you the original list." You state the property once, and the framework throws many different inputs at it automatically.

It's like the difference between checking one specific recipe ("does this exact cake turn out right?") versus stating a kitchen rule ("no matter what ingredients I start with, the oven should never set off the smoke alarm") and then trying countless ingredient combinations to see if the rule ever fails.

> [!tip] Why it matters
> - Explores edge cases you'd never think to write by hand — empty lists, huge numbers, weird Unicode, zeros.
> - Encourages you to think about *what should always be true*, which often clarifies the design itself.
> - When a test fails, good frameworks "shrink" the failing input down to the smallest example that still breaks, making bugs easy to understand.
> - Catches whole categories of bugs with far fewer lines of test code.

## Example
Using Python's `hypothesis` library to test that reversing a list twice returns the original:

```python
from hypothesis import given
from hypothesis import strategies as st

@given(st.lists(st.integers()))
def test_reverse_twice_is_identity(xs):
    assert list(reversed(list(reversed(xs)))) == xs
```

`@given` tells Hypothesis to run this with many randomly generated integer lists. If any list ever breaks the rule, it reports the simplest failing example.

## Diagram
```mermaid
flowchart TD
    A[Define a property that should always hold] --> B[Generator creates many random inputs]
    B --> C[Run property on each input]
    C --> D{Property holds for all?}
    D -->|Yes| E[Test passes]
    D -->|No| F[Shrink to smallest failing input]
    F --> G[Report minimal counterexample]
```

> [!warning] Common pitfalls
> - Writing a property that just re-implements the code under test — then both can be wrong in the same way.
> - Choosing properties that are too weak to catch real bugs, or too strict and fail on valid inputs.
> - Forgetting that random tests can be flaky to reproduce; rely on the framework's saved seed and shrunk examples.
> - Treating it as a full replacement for example-based tests, rather than a powerful complement.

## Review
What is property-based testing?::Testing that a stated rule holds across many auto-generated inputs, instead of a few hand-picked examples. #flashcard
What does "shrinking" mean in property-based testing?::Automatically reducing a failing input to the smallest example that still breaks the property. #flashcard
Name a well-known property-based testing library.::QuickCheck (Haskell), Hypothesis (Python), or FsCheck (.NET). #flashcard

## Related concepts
- [[Fuzz testing]] — also feeds generated inputs, but hunts for crashes rather than checking logical properties.
- Unit testing — example-based tests that property-based tests complement.
- [[Test pyramid]] — property-based tests usually live at the unit/integration layers.
- [[Edge case]] — the unusual inputs property-based testing is great at surfacing.

> [!info]- Learn more
> - [What is property-based testing? (Hypothesis)](https://hypothesis.works/articles/what-is-property-based-testing/)
> - [Property-based testing — how it works and when to use it (Antithesis)](https://antithesis.com/docs/resources/property_based_testing/)
> - [Does your code match your spec? (Kiro)](https://kiro.dev/blog/property-based-testing/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
