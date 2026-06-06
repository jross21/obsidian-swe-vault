---
title: "Parser"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Parser

> [!abstract] In a nutshell
> A parser is a program that reads raw text, like source code, JSON, or HTML, and turns it into a structured form a computer can understand and work with.

## What it is
A parser takes a stream of characters that follow some grammar (a programming language, a config file, a web page) and figures out its structure. Raw text is just symbols to a computer; a parser is what discovers that "this is a function definition, with these arguments, containing this loop." It checks that the text follows the rules of the language and builds an organized representation of it.

Parsing usually happens in two stages. First, a tokenizer (or lexer) chops the text into meaningful chunks called tokens, like numbers, keywords, and operators. Then the parser arranges those tokens into a tree structure, most often an Abstract Syntax Tree (AST), that captures how the pieces relate. Compilers, interpreters, linters, and browsers all rely on parsers as their very first step.

Think of reading a sentence. Your brain doesn't see letters one at a time; it groups them into words (tokenizing) and then figures out the grammar, subject, verb, object (parsing) so the sentence has meaning. A parser does exactly this for code.

> [!tip] Why it matters
> - It's the first step almost every language tool takes: compilers, interpreters, formatters, and syntax highlighters all parse before doing anything else.
> - Parsing is also how programs read structured data formats like JSON, XML, and CSV.
> - A parser is what reports a "syntax error", it's the part that notices your code breaks the grammar.

## Example
Parsing the expression `2 + 3 * 4` produces a tree that respects operator precedence:
```text
Source:  2 + 3 * 4

Tokens:  [2] [+] [3] [*] [4]

Tree (AST):
        (+)
       /   \
      2    (*)
          /   \
         3     4
```
The parser knows `*` binds tighter than `+`, so it nests multiplication deeper, which is what makes the result 14, not 20.

## Diagram
```mermaid
flowchart LR
    A[Raw text or source code] --> B[Tokenizer / lexer]
    B --> C[Stream of tokens]
    C --> D[Parser]
    D --> E[Abstract Syntax Tree]
    E --> F[Compiler, interpreter, or tool]
```

> [!warning] Common pitfalls
> - Confusing tokenizing (splitting into tokens) with parsing (building structure); they are separate stages.
> - Writing fragile hand-rolled parsers with regex for complex formats like HTML, use a real parser instead.
> - Forgetting to handle invalid input gracefully; a parser should report clear syntax errors, not crash.

## Review
What does a parser do?::Reads raw text and turns it into a structured form (often an AST) a computer can work with. #flashcard
What are the two main stages of parsing?::Tokenizing (lexing) into tokens, then parsing those tokens into a tree. #flashcard
What is an AST?::An Abstract Syntax Tree, the tree structure a parser builds to represent a program's structure. #flashcard

## Connections
prerequisite:: [[Syntax]]

## Related concepts
- AST — the tree structure a parser typically produces
- [[Compiler]] — uses a parser as its first step before generating code
- [[Interpreter]] — parses and then directly executes code
- Tokenization — the lexing stage that feeds tokens to the parser
- [[Syntax]] — the grammar rules a parser checks the input against

> [!info]- Learn more
> - [Abstract syntax tree - Wikipedia](https://en.wikipedia.org/wiki/Abstract_syntax_tree)
> - [Abstract Syntax Tree (AST) - Explained in Plain English - DEV Community](https://dev.to/balapriya/abstract-syntax-tree-ast-explained-in-plain-english-1h38)
> - [ast — Abstract syntax trees - Python docs](https://docs.python.org/3/library/ast.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
