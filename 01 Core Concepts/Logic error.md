---
title: "Logic error"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Logic error

> [!abstract] In a nutshell
> A logic error is a flaw where the program runs without crashing but produces the wrong result because the instructions, though valid, do not do what you actually intended.

## What it is
A logic error happens when your code follows all the grammar rules of the language perfectly, so it compiles and runs, but the *logic* behind it is wrong. The computer does exactly what you told it to do, which simply isn't what you meant. There are no error messages or red squiggles to warn you, which is what makes these bugs so sneaky.

Contrast this with a Syntax error, where you break the rules of the language (a missing comma, an unclosed bracket) and the program refuses to run at all. A logic error sails right past those checks.

Think of it like writing a recipe and accidentally writing "add 1 tablespoon of salt" when you meant "1 teaspoon." The recipe is perfectly readable and you can follow every step, but the cake comes out inedible. Nothing in the instructions looks broken, the outcome is just wrong.

> [!tip] Why it matters
> - Logic errors are the hardest [[Bug]]s to find because the program seems to work.
> - They often slip into production and only surface when someone gets a wrong total, a misordered list, or money calculated incorrectly.
> - Catching them is the whole reason we write [[Unit test]]s and do [[Debugging]] and [[Code review]].

## Example
```python
# Goal: calculate the average of three numbers
a, b, c = 4, 8, 6
average = a + b + c / 3   # logic error: division happens before addition
print(average)            # prints 14.0, not the expected 6.0
```
The code runs fine, but operator precedence means only `c` gets divided by 3. The fix is `(a + b + c) / 3`.

## Diagram
```mermaid
flowchart TD
    A[You write code] --> B{Does it follow language rules?}
    B -- No --> C[Syntax error: will not run]
    B -- Yes --> D[Program runs]
    D --> E{Is the output what you intended?}
    E -- Yes --> F[Correct]
    E -- No --> G[Logic error: wrong result, no warning]
```

> [!warning] Common pitfalls
> - Assuming "it compiles" means "it works" — logic errors hide behind successful runs.
> - Off-by-one mistakes (looping one time too many or too few) are classic logic errors.
> - Mixing up operators like `=` and `==`, or `and` and `or`, produces valid code with wrong behavior.
> - Skipping tests means logic errors are discovered by users instead of by you.

## Review
What makes a logic error different from a syntax error?::A syntax error breaks the language rules and stops the program from running, while a logic error runs fine but produces the wrong result. #flashcard
Why are logic errors hard to find?::They produce no error message; the program appears to work, so you must notice the wrong output yourself. #flashcard
What tools help catch logic errors?::Testing, debugging, and code review. #flashcard

## Related concepts
- Syntax error — the other main error type, caught before the program runs
- [[Bug]] — the general term for any defect, of which logic errors are one kind
- [[Debugging]] — the process of tracking down and fixing errors like these
- [[Unit test]] — automated checks that catch wrong outputs early
- [[Edge case]] — unusual inputs where logic errors love to hide

> [!info]- Learn more
> - [Syntax & Logic Errors - GCSE Computer Science Revision Notes](https://www.savemyexams.com/gcse/computer-science/ocr/22/revision-notes/9-producing-robust-programs/defensive-design-and-testing/identify-syntax-and-logic-errors-in-testing/)
> - [Difference between Syntax Errors and Logical Errors in programming](https://medium.com/scientific-zoom/difference-between-syntax-errors-and-logical-errors-in-programming-ceb605d19b00)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
