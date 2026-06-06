---
title: "Infrastructure as Code (IaC)"
aliases: ["IaC", "Infrastructure as Code (IaC)"]
tags: ["sdlc/practice", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Infrastructure as Code

> [!abstract] In a nutshell
> Defining servers and infrastructure in version-controlled files instead of clicking dashboards.

## What it is
Infrastructure as Code (IaC) means describing the servers, networks, databases, and other plumbing your software needs in plain text files, then letting a tool read those files and build everything for you. Instead of logging into a cloud control panel and clicking buttons to create a server, you write down "I want a server like this," and the tool makes it happen automatically.

Because the setup lives in files, you can put it under [[Version control]] just like your application code — review changes, see who changed what, and roll back a bad configuration. Spinning up an identical copy of your whole setup becomes a matter of running the files again, rather than remembering every click you made last time.

Think of it as the difference between assembling furniture by trial and error versus following a printed instruction sheet. With the instructions, anyone can rebuild the exact same piece, the same way, every time — and if a step was wrong, you fix the sheet, not just this one chair.

> [!tip] Why it matters
> - Makes infrastructure repeatable — you can recreate the same setup in dev, staging, and [[Production]] without manual drift.
> - Changes become reviewable and auditable because they go through [[Version control]] and code review like any other code.
> - Reduces "it works on that one server nobody remembers configuring" mysteries.
> - Speeds up disaster recovery — rebuild everything from the files instead of from memory.

## Example
A short snippet describing a server in declarative config (Terraform-style):

```hcl
resource "aws_instance" "web" {
  ami           = "ami-0abcd1234"
  instance_type = "t3.micro"
  tags = { Name = "web-server" }
}
```

Running the tool reads this file and creates exactly that server — no dashboard clicking, and the same file recreates it anywhere.

> [!warning] Common pitfalls
> - Making changes by hand in the dashboard *and* in the files, so the two fall out of sync and the tool gets confused.
> - Storing secrets (passwords, [[API]] keys) directly in the files where anyone reading the repo can see them.
> - Treating IaC files as write-once and never reviewing them, losing the benefit of [[Version control]].
> - Assuming the files are documentation enough — they describe *what* but not always *why*, so pair them with [[Documentation]].

## Review
What does Infrastructure as Code mean in one sentence?::Describing servers, networks, and other infrastructure in version-controlled text files that a tool reads to build everything automatically. #flashcard
Why does putting infrastructure in files make it auditable?::Because the files go through version control and code review, so you can see who changed what and roll back a bad configuration. #flashcard
What pitfall causes IaC files to fall out of sync with reality?::Making changes by hand in the dashboard *and* in the files, so the two diverge and the tool gets confused. #flashcard

> [!info]- Learn more
> - [What is Infrastructure as Code with Terraform? (HashiCorp)](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/infrastructure-as-code)
> - [What is Terraform & Infrastructure as Code? (Pluralsight)](https://www.pluralsight.com/resources/blog/cloud/what-is-terraform-infrastructure-as-code-iac)

## Related concepts
- [[DevOps]] — A culture and toolset uniting development and operations to ship and run software smoothly.
- [[Cloud computing]] — Renting computing resources (servers, storage, databases) over the internet on demand.
- [[Version control]] — Recording and managing changes to files over time so you can review or revert.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
