---
title: "GitOps"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# GitOps

> [!abstract] In a nutshell
> Managing infrastructure and deployments through Git, so the repo is the single source of truth.

## What it is
GitOps is a way of running systems where the desired state of your infrastructure and applications lives entirely in a [[Git]] repository. Instead of logging into servers and changing things by hand, you describe what you want — which version runs, how many copies, what settings — as files in Git. An automated tool then continuously makes the real system match what those files say.

Think of it like a master blueprint for a building. The blueprint in the filing cabinet is the single agreed truth of how the building should look. If someone knocks down a wall that isn't on the blueprint, the system notices the mismatch and either flags it or rebuilds the wall to match. With GitOps, Git holds the blueprint and the automation keeps reality in sync with it.

Because every change goes through Git, you get all of Git's benefits for free: a full history of who changed what and when, code review through [[pull request]]s before anything ships, and easy rollbacks (just revert to a previous commit). The system is described declaratively — you state the end goal, and the tooling figures out how to get there.

> [!tip] Why it matters
> - Git becomes the single source of truth, so the real system and the documented state never drift apart.
> - Every change is reviewed, audited, and reversible through normal Git workflows.
> - Rollbacks are simple: revert the commit and the system converges back.
> - Improves security and visibility — changes are traceable and approved, not made by hand on servers.

## Example
A GitOps deployment to upgrade an app version:

```yaml
# deployment.yaml in the Git repo (the source of truth)
spec:
  replicas: 3
  containers:
    - name: web
      image: myapp:v2.4.0   # change to v2.5.0 via a pull request
```

Merge the [[pull request]] changing the image tag, and the GitOps tool automatically rolls out v2.5.0 — no manual server commands needed.

## Diagram
```mermaid
flowchart LR
    A[Developer opens pull request] --> B[Review and merge to Git]
    B --> C[GitOps operator detects change]
    C --> D[Applies desired state to cluster]
    D --> E[Real system matches Git]
```

> [!warning] Common pitfalls
> - Making manual changes directly on servers, which drift from Git and get overwritten.
> - Storing secrets in plain text in the repo instead of using a secrets manager.
> - Forgetting that the repo is now production-critical — its access controls matter a lot.
> - Assuming GitOps is only for Kubernetes; the principle applies to any declarative system.

## Review
- What is GitOps?::Managing infrastructure and deployments through Git so the repository is the single source of truth. #flashcard
- How do you roll back a change in GitOps?::Revert the commit in Git, and the automation converges the system back to that state. #flashcard
- Why is GitOps declarative?::You describe the desired end state in files, and tooling makes reality match it. #flashcard

## Related concepts
- [[Git]] — the version control system at the center of GitOps.
- [[Infrastructure as code]] — closely related practice GitOps builds on.
- [[Pull request]] — the review gate every GitOps change passes through.
- [[CI|CI-CD]] — automated pipelines that GitOps deployments often plug into.

> [!info]- Learn more
> - [What is GitOps? (Red Hat)](https://www.redhat.com/en/topics/devops/what-is-gitops)
> - [What Is GitOps? (Atlassian Git Tutorial)](https://www.atlassian.com/git/tutorials/gitops)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
