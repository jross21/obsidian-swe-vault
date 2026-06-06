---
title: "Tokenization"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Tokenization

> [!abstract] In a nutshell
> Breaking text into the small units (tokens) that a language model actually processes.

## What it is
A language model doesn't read words the way you do. Before any text reaches the model, it gets chopped into small pieces called **tokens**. A token might be a whole word, a chunk of a word, a single character, or even punctuation. Each token is then turned into a number, because models only work with numbers.

Tokenization is the rule-set that decides where to make those cuts. Common words like "the" usually become a single token, while a rare or long word like "unbelievable" might split into several pieces such as `un`, `believ`, `able`. This lets the model handle words it has never seen by reassembling them from familiar parts.

Think of it like slicing a loaf of bread before making sandwiches. You can't work with the whole loaf at once, so you cut it into manageable slices. Tokenization is that slicing step for text, and the size and shape of the slices are decided in advance by the tokenizer.

> [!tip] Why it matters
> - Models charge and limit usage by token count, not word count, so understanding tokens helps you predict cost and fit within a model's context window.
> - The tokenizer's vocabulary directly shapes what the model can learn and how efficiently it runs.
> - Quirky behavior (bad math, mangled rare words, weird handling of code) often traces back to how text was tokenized.

## Example
The sentence below shows roughly how a tokenizer might split English text. Notice "tokenization" breaks into subword pieces:

```text
Input:  "Tokenization is fun!"
Tokens: ["Token", "ization", " is", " fun", "!"]
IDs:    [30642,    1634,     318,   1257,  0]
```

Each token maps to an integer ID that the model looks up in its vocabulary. Five tokens, not three words.

## Diagram
```mermaid
flowchart LR
    A[Raw text] --> B[Tokenizer]
    B --> C[Tokens]
    C --> D[Token IDs as numbers]
    D --> E[Language model]
```

> [!warning] Common pitfalls
> - Assuming one word equals one token. Long, rare, or non-English words can become many tokens, inflating cost and length.
> - Forgetting that spaces and punctuation often count as part of a token.
> - Pasting code or data and being surprised the token count is far higher than expected.
> - Treating token limits as character limits. They are not the same.

## Review
What is a token in a language model?::The smallest unit of text the model processes, often a word, subword, or character, converted to a number. #flashcard
Why might one English word become several tokens?::Subword tokenizers split rare or long words into familiar pieces so the model can handle words it hasn't seen. #flashcard

## Related concepts
- [[Large language model]] — consumes tokens as its basic input and output unit.
- [[Embedding]] — turns each token ID into a vector of numbers the model can reason over.
- [[Prompt]] — the text you send, whose length is measured in tokens.
- [[Model]] — the trained system that predicts the next token.

> [!info]- Learn more
> - [Tokenization in NLP - GeeksforGeeks](https://www.geeksforgeeks.org/nlp/nlp-how-tokenizing-text-sentence-words-works/)
> - [Tokenization in large language models, explained](https://seantrott.substack.com/p/tokenization-in-large-language-models)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
