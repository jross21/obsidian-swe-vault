---
title: "SSH"
aliases: []
tags: ["dev-tooling/tool", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# SSH

> [!abstract] In a nutshell
> A secure way to log into and run commands on a remote machine over a network.

## What it is
**SSH** (short for Secure Shell) lets you control another computer — usually a [[Server]] somewhere far away — as if you were sitting in front of it. You type commands in your own [[Terminal]], and they run on the remote machine, with the results coming back to you.

The "secure" part is the whole point. Everything sent between you and the remote machine is encrypted, so even if someone is snooping on the network, they can't read your commands, passwords, or data. SSH also supports logging in with a cryptographic key pair instead of a password, which is both safer and more convenient.

Think of it like a secure remote-control link to a computer in another building. You press the buttons here, the machine over there responds, and the line between you is scrambled so no eavesdropper can listen in.

> [!tip] Why it matters
> - It's how you access and manage servers safely, including ones in the cloud.
> - It powers everyday tasks like deploying code and copying files securely.
> - Key-based login removes the need to type (and risk leaking) passwords.

## Example
Logging into a remote server:
```bash
ssh user@server
```
After connecting, your terminal is effectively "on" that server — every command you type now runs there until you log out.

> [!warning] Common pitfalls
> - Leaving password login on when key-based login is far more secure.
> - Letting a private key fall into the wrong hands; it's the equivalent of handing over a master key.
> - Ignoring the "host authenticity" warning on first connect, which exists to protect you from connecting to an imposter machine.

## Review
What does SSH let you do, and what makes it "secure"?::It lets you log into and run commands on a remote machine as if you were there, with all traffic encrypted so eavesdroppers can't read your commands, passwords, or data. #flashcard
Why is key-based SSH login preferred over password login?::A cryptographic key pair is both safer and more convenient, removing the need to type (and risk leaking) a password. #flashcard
What does the "host authenticity" warning on first connection protect you from?::Connecting to an imposter machine pretending to be the server you intended to reach. #flashcard

> [!info]- Learn more
> - [What is SSH? | Cloudflare](https://www.cloudflare.com/learning/access-management/what-is-ssh/)
> - [Secure Shell — Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)

## Related concepts
- [[Terminal]] — A text window where you type commands to control your computer directly.
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Security]]

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
