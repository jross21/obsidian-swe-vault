---
title: "TypeScript"
aliases: []
tags: ["programming-languages/web", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web"
status: new
level: intermediate
---

# TypeScript

> [!abstract] In a nutshell
> JavaScript with added static types that catch errors before running.

## What it is
TypeScript is [[JavaScript]] with a safety layer bolted on. You write code that looks almost exactly like JavaScript, but you also get to label what kind of value each thing is — this is text, this is a number, this function returns a date. A checker then reads those labels before your code ever runs and warns you when something doesn't line up, like passing text where a number was expected.

Browsers can't run TypeScript directly, so a [[Transpiler]] strips the type labels away and turns it back into plain JavaScript before it ships. The types are purely a tool for you and your editor while writing code.

Think of it like a recipe where every ingredient is labeled with its measurement. Plain JavaScript lets you grab "some flour" and hope for the best; TypeScript insists you say "200 grams of flour," so a mistake gets spotted at the counter instead of after the cake collapses.

> [!tip] Why it matters
> - It catches whole categories of bugs before the code runs, which matters enormously on big codebases.
> - Your editor can autocomplete and suggest accurately because it knows the shape of your data.
> - It has become an industry default for serious frontends and large team projects, where many people touch the same code.

## Example
```typescript
function greet(name: string): string {
  return "Hello, " + name;
}

greet(42); // Error caught before running: 42 is not a string
```
The `: string` labels tell the checker what's allowed, so the bad call is flagged instantly.

> [!warning] Common pitfalls
> - TypeScript types vanish at runtime — they don't protect you from bad data arriving from an [[API]] or user input.
> - The escape hatch `any` turns off checking for a value; overusing it throws away the whole point.
> - Beginners sometimes fight the type checker instead of letting it guide them toward clearer code.

## Review
What does TypeScript add on top of JavaScript and what problem does it solve?::It adds static type labels that a checker reads before the code runs, catching whole categories of bugs (like passing text where a number is expected) early. #flashcard
Why can't browsers run TypeScript directly?::A transpiler must first strip the type labels and turn it back into plain JavaScript before it ships — the types are only a tool while writing code. #flashcard
Why doesn't TypeScript protect you from bad data from an API or user input?::TypeScript's types vanish at runtime, so they can't validate values that arrive while the program is running. #flashcard

> [!info]- Learn more
> - [The TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
> - [TypeScript: The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)

## Related concepts
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).
- [[Transpiler]] — A compiler that converts one high-level language into another high-level language.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
