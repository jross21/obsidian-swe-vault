---
title: "Bash / shell scripting"
aliases: ["Bash / shell scripting", "Scripting", "shell scripting"]
tags: ["programming-languages/scripting", "type/language"]
category: "Programming Languages"
sub-category: "Scripting"
status: new
level: intermediate
---

# Bash shell scripting

> [!abstract] In a nutshell
> A scripting language for automating tasks in a Unix/Linux terminal.

## What it is
Bash is the language you use to give commands to a Unix or Linux computer through its [[Terminal]] — the text window where you type instructions instead of clicking buttons. Every command you can type by hand (copy a file, search text, restart a service) can also be saved into a file called a *script*, and Bash will run them all in order, automatically.

That's the real power: shell scripting lets you bundle up a repetitive sequence of steps and run it with a single command. The [[Shell]] is the program that reads your commands and carries them out, and Bash is the most common shell. You're essentially writing down a to-do list that the computer executes for you, the same way you'd do it by hand — just faster and without typos.

Think of Bash like writing a recipe card for a chore you do constantly. Instead of remembering and repeating ten steps every time, you write them down once, then just say "make the usual" and it all happens.

> [!tip] Why it matters
> - It's the glue that holds [[Automation]] together — deployment scripts, server setup, backups, and routine maintenance all lean on it.
> - It's everywhere in DevOps and server work, so almost any technical job touching servers expects basic shell skills.
> - Small scripts save enormous time by eliminating repetitive manual steps and reducing human error.

## Example
A concrete example is automating server setup. A tiny script that greets you and lists files:

```bash
#!/bin/bash
echo "Setting up..."
mkdir -p logs
ls -la
```

Save it, run it from the [[CLI]], and those steps execute every time without retyping them.

> [!warning] Common pitfalls
> - Bash syntax is famously finicky — a stray space around an `=` or a missing quote can break a script in confusing ways.
> - Scripts that work on one machine can fail on another due to different tools or shell versions; test where it will actually run.
> - For anything complex (lots of logic, data structures), a real language like Python is usually easier and safer than a sprawling Bash script.

## Review
What is the core power that shell scripting gives you over typing commands by hand?::You can bundle a repetitive sequence of terminal commands into a script file and run them all in order with a single command. #flashcard
What is the relationship between Bash and the shell?::The shell is the program that reads and carries out your commands; Bash is the most common shell. #flashcard
When is a real language like Python usually a better choice than a Bash script?::For anything complex — lots of logic or data structures — where Bash becomes harder to write and maintain safely. #flashcard

> [!info]- Learn more
> - [Bash Reference Manual (GNU, official)](https://www.gnu.org/software/bash/manual/bash.html)
> - [Bash Scripting Tutorial (freeCodeCamp)](https://www.freecodecamp.org/news/bash-scripting-tutorial-linux-shell-script-and-command-line-for-beginners/)

## Related concepts
- [[Shell]] — The program inside a terminal that interprets your commands and runs them.
- [[Terminal]] — A text window where you type commands to control your computer directly.
- [[CLI]] — Interacting with a program by typing text commands rather than clicking.
- [[Automation]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
