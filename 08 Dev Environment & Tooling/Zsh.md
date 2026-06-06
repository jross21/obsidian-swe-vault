---
title: "Zsh"
aliases: []
tags: ["dev-tooling/environment", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Environment"
status: new
level: intermediate
---

# Zsh

> [!abstract] In a nutshell
> A modern, feature-rich shell that is now the default on macOS.

## What it is
A [[Shell]] is the program inside your [[Terminal]] that reads the text commands you type and tells the computer to run them. Zsh (short for "Z shell") is one particular shell — a modern, polished one that Apple chose to make the default on macOS a few years ago.

For a long time the most common shell was [[Bash shell scripting|Bash]]. Zsh does everything Bash does and adds nicer conveniences on top: smarter tab-completion, better suggestions, spelling correction, and easy theming through add-on frameworks.

Think of it like word processors. A plain text editor and a fancy one both let you type letters, but the fancy one adds spell-check, auto-formatting, and templates. Bash is the plain editor; Zsh is the fancier one that does the same core job with more comfort.

> [!tip] Why it matters
> - It is the default shell on macOS, so most Mac developers use it whether they realize it or not.
> - Its tab-completion and suggestions make typing long commands faster and less error-prone.
> - It is highly customizable (popular setups like "Oh My Zsh" add themes and shortcuts), which many developers enjoy.

## Example
```zsh
# When you open Terminal on a modern Mac, the prompt is running Zsh.
# Type part of a command and press Tab — Zsh suggests completions:
git che<Tab>     # expands to: git checkout
```
Here Zsh fills in the rest of the word for you instead of making you type it all out.

> [!warning] Common pitfalls
> - Assuming a script written for Zsh will run identically in [[Bash shell scripting|Bash]] — most basics carry over, but advanced features differ.
> - Forgetting that Zsh reads its own startup files (like `.zshrc`), not Bash's `.bashrc`, so settings don't transfer automatically.
> - Thinking Zsh is a different [[Terminal]] — it is the shell *inside* the terminal, not the window itself.

## Review
What does Zsh add on top of Bash?::Conveniences like smarter tab-completion, better suggestions, spelling correction, and easy theming via frameworks like Oh My Zsh. #flashcard
Why do most modern Mac developers use Zsh?::It is the default shell on macOS, so it runs in Terminal whether or not they realize it. #flashcard
Which startup file does Zsh read instead of Bash's .bashrc?::Its own .zshrc, so Bash settings don't transfer automatically. #flashcard

> [!info]- Learn more
> - [The Zsh Shell - Mac Tutorial (Code2care)](https://code2care.org/zsh/zsh-shell-mac-tutorial/)
> - [Change the default shell in Terminal on Mac (Apple Support)](https://support.apple.com/guide/terminal/change-the-default-shell-trml113/mac)

## Related concepts
- [[Bash shell scripting]] — A scripting language for automating tasks in a Unix/Linux terminal.
- [[Shell]] — The program inside a terminal that interprets your commands and runs them.
- [[Terminal]] — A text window where you type commands to control your computer directly.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
