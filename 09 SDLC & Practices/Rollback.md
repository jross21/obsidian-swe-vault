---
title: "Rollback"
aliases: []
tags: ["sdlc/practice", "type/practice"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Rollback

> [!abstract] In a nutshell
> Reverting to a previous working version after a bad deploy.

## What it is
A rollback is what you do when a new release goes wrong: you switch the live system back to the last version that worked. Instead of frantically trying to fix the broken new code under pressure, you undo the change, restore the known-good state, and buy yourself time to investigate calmly.

Rollbacks are a core safety mechanism around [[Deployment]]. Teams that release often plan for them in advance so that reverting is fast and reliable — sometimes a single command or button. The faster you can roll back, the less time users spend staring at a broken app.

Think of it like the undo button in a word processor. You make a change, realize it made things worse, and hit undo to get back exactly where you were. A rollback is the production equivalent: undo for a release.

> [!tip] Why it matters
> - It's your safety valve — when a release breaks things, rolling back restores service quickly while you figure out the real fix.
> - It lowers the Risk of deploying, which encourages shipping smaller changes more often.
> - It separates "stop the bleeding" from "diagnose the [[Bug]]," so users aren't held hostage while you debug.

## Example
A new version of a checkout page starts crashing for users. The on-call engineer doesn't try to patch it live — they roll back:

```bash
# revert the deployment to the previous known-good release
deploy rollback --to v3.4.2
# site is healthy again in under a minute; investigate v3.5.0 calmly
```

> [!warning] Common pitfalls
> - Assuming a rollback is always clean — if the new version changed the [[Database]] structure, reverting the code may not be enough.
> - Never practicing rollbacks, so the one time you need it, the process is untested and slow.
> - Trying to debug and fix in production instead of rolling back first to stop the impact on users.
> - Confusing a rollback with a fix — it restores the old state but doesn't address why the new release failed.

## Review
What does a rollback actually do when a release goes wrong?::It switches the live system back to the last known-good version, restoring service quickly while you investigate the fix. #flashcard
Why might a rollback not be a clean undo?::If the new version changed the database structure, reverting the code alone may not be enough to restore a working state. #flashcard
How does a rollback differ from a fix?::A rollback restores the old state to stop the impact, but it doesn't address why the new release failed. #flashcard

> [!info]- Learn more
> - [Understanding Rollbacks in Software Development (Harness)](https://www.harness.io/blog/understanding-software-rollbacks)
> - [What Is Rollback in Deployment and When to Use It (TMS)](https://tms-outsource.com/blog/posts/what-is-rollback-in-deployment/)

## Related concepts
- [[Deployment]] — Releasing software to an environment where it runs (especially production).
- [[Version control]] — Recording and managing changes to files over time so you can review or revert.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
