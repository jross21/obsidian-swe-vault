---
title: "Hashing"
aliases: []
tags: ["core-concepts/concepts", "type/concept", "topic/security"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Hashing

> [!abstract] In a nutshell
> Turning data into a fixed-size fingerprint via a one-way function.

## What it is
Hashing runs any piece of data — a word, a file, a whole book — through a function that spits out a short, fixed-length string of characters called a hash. The same input always produces the same hash, but you can't run the process backward to recover the original data from the hash. That's why it's called "one-way."

Think of it like a blender making a smoothie. You can throw in specific fruits and always get the exact same smoothie, but once it's blended you can never pull the original strawberries back out. The smoothie is a fingerprint of what went in — change one ingredient and it tastes noticeably different.

A good hash function has another handy property: even a tiny change to the input (one letter, one pixel) produces a wildly different hash. That makes hashes great for detecting whether two things are identical.

> [!tip] Why it matters
> - **Fast lookups:** hashing is the engine behind a [[Hash map]], letting programs find a value almost instantly by its key.
> - **Password safety:** systems store the *hash* of your password, not the password itself. Even if the database leaks, attackers can't easily reverse the hashes to get real passwords. This is a [[Security]] cornerstone.
> - **Integrity checks:** comparing a file's hash before and after transfer tells you whether it was corrupted or tampered with.

## Example
When you sign up for a site, it doesn't save your actual password. It saves something like:
```
"hunter2"  ->  ef797c8118f02dfb649607dd5d3f8c76...
```
Next time you log in, the site hashes what you typed and checks whether it matches the stored hash — it never needs to know your real password.

> [!warning] Common pitfalls
> - Confusing hashing with [[Encryption vs encoding vs hashing|encryption]]. Encryption is reversible with a key; hashing is one-way and cannot be undone.
> - Using fast, general-purpose hashes for passwords. Passwords need slow, salted hashes (like bcrypt) specifically designed to resist guessing.
> - Assuming hashes are perfectly unique. Rare "collisions" (two inputs sharing a hash) exist, which is why outdated algorithms like MD5 are unsafe.

## Review
What makes hashing a "one-way" function?::The same input always produces the same fixed-size hash, but you cannot run the process backward to recover the original data from the hash. #flashcard
Why do systems store the hash of a password instead of the password?::Even if the database leaks, attackers can't easily reverse the hashes to obtain the real passwords. #flashcard
Why are fast general-purpose hashes (or MD5) unsafe for passwords?::Passwords need slow, salted hashes (like bcrypt) to resist guessing, and weak algorithms like MD5 are prone to collisions. #flashcard

> [!info]- Learn more
> - [Cryptographic hash function (Wikipedia)](https://en.wikipedia.org/wiki/Cryptographic_hash_function)
> - [Password Storage Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## Connections
prerequisite:: [[Hash map]]

## Related concepts
- [[Hash map]] — A collection that stores values by a unique key for near-instant lookup.
- [[Encryption vs encoding vs hashing]] — Encryption hides data reversibly with a key; encoding reformats data (not secret); hashing is one-way.
- [[Security]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
