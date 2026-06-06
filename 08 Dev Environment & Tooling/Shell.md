---
title: "Shell"
aliases: []
tags: ["dev-tooling/environment", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Environment"
status: new
level: intermediate
---

# Shell

> [!abstract] In a nutshell
> The program inside a terminal that interprets your commands and runs them.

## What it is
A shell is the program that actually reads the commands you type and makes the computer do them. When you open a [[Terminal]] and type something like `cd` or `ls`, it's the shell — not the terminal window itself — that understands those words, figures out what you mean, and runs the corresponding action.

The shell is named for its role: it's the outer "shell" wrapped around the core of the operating system, translating your human-friendly typed commands into instructions the system can execute. Different shells exist — [[Bash]], Zsh, and PowerShell are common ones — and they each have their own features and syntax, though the basics are largely similar.

Think of the shell as a translator standing between you and a powerful machine that only speaks its own language. You speak in commands, the translator passes your request to the machine, and it relays the answer back. Swap in a different translator (a different shell) and you get slightly different phrasing and extra abilities, but the same basic job.

> [!tip] Why it matters
> - It's what actually understands and runs commands like `cd`, `ls`, and the rest.
> - Choosing a shell (Bash, Zsh) affects available shortcuts, autocompletion, and scripting features.
> - Shells can run scripts, letting you automate sequences of commands — see [[Bash shell scripting]].

## Example
You type `ls -l` in your terminal. The [[Zsh]] shell parses that, recognizes `ls` with the `-l` option, runs it, and prints a detailed file listing back to you.

> [!warning] Common pitfalls
> - Confusing the shell (the interpreter) with the [[Terminal]] (the window it runs in).
> - Assuming commands work identically everywhere — syntax differs between shells, especially Bash/Zsh versus PowerShell.
> - Not knowing which shell you're actually using, then copying commands that don't work in it.

## Review
What is a shell?::The program that reads the commands you type in a terminal, interprets what you mean, and runs the corresponding actions on the system. #flashcard
Why does choosing a shell (Bash, Zsh) matter?::Different shells offer different shortcuts, autocompletion, scripting features, and syntax, even though the basics are largely similar. #flashcard
What is a common pitfall when copying commands between shells?::Assuming commands work identically everywhere — syntax differs between shells, especially Bash/Zsh versus PowerShell. #flashcard

> [!info]- Learn more
> - [Command-line shell - ArchWiki](https://wiki.archlinux.org/title/Command-line_shell)
> - [Linux Shells for Beginners - freeCodeCamp](https://www.freecodecamp.org/news/linux-shells-explained/)

## Related concepts
- [[Bash shell scripting]] — A scripting language for automating tasks in a Unix/Linux terminal.
- [[Zsh]] — A modern, feature-rich shell, now the default on macOS.
- [[Terminal]] — A text window where you type commands to control your computer directly.
- [[CLI]] — Interacting with a program by typing text commands rather than clicking.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
