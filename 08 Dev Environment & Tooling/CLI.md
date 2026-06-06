---
title: "CLI (Command-Line Interface)"
aliases: ["CLI (Command-Line Interface)", "Command-Line Interface"]
tags: ["dev-tooling/concept", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Concept"
status: new
level: intermediate
---

# CLI

> [!abstract] In a nutshell
> Interacting with a program by typing text commands rather than clicking buttons.

## What it is
A CLI, or command-line interface, is a way of using a program by typing instructions as text. Instead of clicking buttons and menus, you type a command, press Enter, and the program does what you asked. You type these commands inside a [[Terminal]], where a [[Shell]] reads them and runs them.

This is the opposite of a [[GUI]] (graphical user interface), where you point and click. With a CLI, everything is words: the name of the tool, plus options that fine-tune what it does.

Imagine ordering at a restaurant. A GUI is like pointing at pictures on a menu. A CLI is like telling the waiter exactly what you want in a precise sentence: "a medium coffee, no sugar, oat milk." It takes a little learning, but once you know the words you can ask for very specific things very quickly.

> [!tip] Why it matters
> - CLIs are fast: an experienced person can do in one typed line what might take many clicks.
> - They are scriptable — you can save commands in a file and run them automatically, which clicking can't easily do.
> - Most professional developer tools (version control, package managers, cloud tools) are controlled mainly through a CLI.

## Example
```bash
git status          # ask Git what has changed
npm install         # download a project's dependencies
aws s3 ls           # list your files in Amazon's cloud storage
```
Each line is a tool name (`git`, `npm`, `aws`) followed by a command telling it what to do.

> [!warning] Common pitfalls
> - Expecting friendly error messages — CLIs are often terse, so a typo may give a cryptic response.
> - Forgetting that the CLI cares about exact spelling, spaces, and capitalization.
> - Assuming a CLI is "harder" than a [[GUI]]; it is just different, and often quicker once learned.
> - Running a powerful command (like one that deletes files) without double-checking it first.

## Review
How does a CLI differ from a GUI in how you interact?::With a CLI you type text commands; with a GUI you point and click visual elements. #flashcard
Why are CLIs valued by professional developers?::They are fast, scriptable, and how most professional tools (version control, package managers, cloud tools) are controlled. #flashcard
In a CLI command like `git status`, what are the two parts?::A tool name (`git`) followed by a command or options telling it what to do. #flashcard

> [!info]- Learn more
> - [What is a CLI? (GitHub)](https://github.com/resources/articles/what-is-a-cli)
> - [Command-line interface (Wikipedia)](https://en.wikipedia.org/wiki/Command-line_interface)

## Related concepts
- [[Terminal]] — A text window where you type commands to control your computer directly.
- [[Shell]] — The program inside a terminal that interprets your commands and runs them.
- [[GUI]] — Interacting via visual elements you click, as opposed to typing commands.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
