---
title: "Parsing"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Parsing

> [!abstract] In a nutshell
> Parsing is reading a stream of raw text or tokens and figuring out its grammatical structure so a program can understand and act on it.

## What it is
Parsing means taking a flat piece of input — a line of code, a date string, a chunk of JSON — and working out how the pieces fit together according to a set of rules called a grammar. The result is usually a structured representation, like a tree, that the rest of the program can walk through and reason about.

A common first step is breaking the input into small chunks called Tokens (this part is often called lexing or tokenizing). Then the parser arranges those tokens into a hierarchy: which parts are statements, which are expressions, which belong inside which. If the input breaks the grammar rules, parsing fails with a syntax error.

Think of diagramming a sentence in school. The words are already there ("The cat sat on the mat"), but you draw lines showing that "the cat" is the subject and "sat on the mat" is what it did. Parsing does the same thing to text, turning a flat line into a structure that reveals meaning.

> [!tip] Why it matters
> - Every compiler, interpreter, and browser parses source code or markup before it can run or render anything.
> - Reading config files, command-line arguments, log lines, CSVs, and API responses all involve parsing.
> - Understanding parsing helps you read confusing "syntax error" messages and know roughly where things went wrong.

## Example
```python
import json

# A flat string of text...
raw = '{"name": "Ada", "age": 36}'

# ...parsed into a structured Python dictionary
data = json.loads(raw)

print(data["name"])  # Ada
```
`json.loads` is a parser: it reads the text, checks it follows JSON rules, and hands back a structure you can index into.

## Diagram
```mermaid
flowchart LR
    A[Raw input text] --> B[Tokenizer breaks into tokens]
    B --> C[Parser applies grammar rules]
    C --> D[Structured tree]
    C -->|rules broken| E[Syntax error]
```

> [!warning] Common pitfalls
> - Confusing tokenizing (splitting into pieces) with parsing (arranging those pieces into structure) — they are two separate stages.
> - Writing your own parser for formats that already have battle-tested libraries (JSON, XML, dates), which usually invites bugs.
> - Assuming a "syntax error" means a deep problem; it usually just means the input didn't match the expected grammar at some point.

## Review
What is the main job of a parser?::To take flat input and build a structured representation based on grammar rules. #flashcard
What stage usually comes before parsing?::Tokenizing (lexing), which splits the input into small tokens. #flashcard
What happens when input breaks the grammar rules?::Parsing fails with a syntax error. #flashcard

## Related concepts
- Tokens — the small pieces parsing works with after splitting input.
- [[Compiler]] — uses a parser as one of its early stages.
- Abstract Syntax Tree — the tree structure many parsers produce.
- [[JSON]] — a common data format that programs parse constantly.

> [!info]- Learn more
> - [Parsing - Wikipedia](https://en.wikipedia.org/wiki/Parsing)
> - [Introduction to Parsers - GeeksforGeeks](https://www.geeksforgeeks.org/compiler-design/introduction-of-parsing-ambiguity-and-parsers-set-1/)
> - [What is a Parser? Definition, Types and Examples](https://www.techtarget.com/searchapparchitecture/definition/parser)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
