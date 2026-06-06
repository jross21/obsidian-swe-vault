---
title: "Bash"
aliases: []
tags: ["dev-tooling/environment", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Environment"
status: new
level: intermediate
---

# Bash

> [!abstract] In a nutshell
> A widely used shell and scripting language on Linux and Mac.

## What it is
Bash is one of the most common [[Shell]]s — the program that reads your typed commands and runs them inside a [[Terminal]]. For decades it was the default on Linux and Mac, so an enormous amount of tutorials, scripts, and tooling assume you're using it. Its name stands for "Bourne Again Shell," a play on the older shell it replaced.

Bash is two things at once. Interactively, it's where you type commands one at a time. As a scripting language, it lets you save a series of commands into a file (a script) and run them all together — automating repetitive tasks like setting up a project, processing files, or deploying code (this is what [[Bash shell scripting]] is all about).

Think of Bash like a recipe card system in a kitchen. You can call out steps one at a time as you cook, or write the whole recipe down once and follow it exactly every time — getting the same result without re-thinking each step. Bash scripts are those written-down recipes for your computer.

> [!tip] Why it matters
> - It's the default for automation and server work, so basic fluency is broadly useful.
> - Countless setup, build, and deployment scripts you'll encounter are written in Bash.
> - Knowing it lets you automate repetitive command-line work instead of doing it by hand each time.

## Example
```bash
bash deploy.sh
```
This runs a script named `deploy.sh`, executing every command inside it in order — for example, building the app, copying files to a [[Server]], and restarting the service.

> [!warning] Common pitfalls
> - Bash syntax is famously picky — extra spaces around `=`, missing quotes around variables, and similar small errors cause confusing failures.
> - Assuming Bash is everywhere by default; modern macOS now ships with [[Zsh]] as the default shell instead.
> - Running a downloaded script without reading it first — a Bash script can do anything to your machine, including destructive actions.

## Review
What does the name "Bash" stand for?::"Bourne Again Shell," a play on the older Bourne shell it replaced. #flashcard
In what two ways is Bash used?::Interactively (typing commands one at a time) and as a scripting language (saving a series of commands in a file to run together and automate tasks). #flashcard
Why should you read a downloaded Bash script before running it?::A Bash script can do anything to your machine, including destructive actions. #flashcard

> [!info]- Learn more
> - [Bash (Unix shell) - Wikipedia](https://en.wikipedia.org/wiki/Bash_(Unix_shell))
> - [What is Bash (Bourne Again Shell)? - TechTarget](https://www.techtarget.com/searchdatacenter/definition/bash-Bourne-Again-Shell)

## Related concepts
- [[Shell]] — The program inside a terminal that interprets your commands and runs them.
- [[Terminal]] — A text window where you type commands to control your computer directly.
- [[Bash shell scripting]] — A scripting language for automating tasks in a Unix/Linux terminal.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
