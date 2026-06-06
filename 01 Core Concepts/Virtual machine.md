---
title: "Virtual machine (VM)"
aliases: ["Virtual machine (VM)", "VM"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Virtual machine

> [!abstract] In a nutshell
> A software layer that emulates a computer, letting code run in a controlled, portable way.

## What it is
A virtual machine is a "pretend computer" made entirely of software. It behaves like a real machine with its own processor, memory, and storage, but it actually runs inside another computer. Your code talks to the virtual machine, and the virtual machine handles the messy details of the real hardware underneath.

There are two common flavors. One kind emulates a whole computer so you can run an entire operating system inside it (this is what cloud servers usually are). The other kind, like the Java Virtual Machine (JVM), runs program instructions in a portable form called [[Bytecode]] so the same compiled program works on any machine that has the [[Runtime]] installed.

Think of it like a flight simulator. The simulator looks and feels like a real cockpit, but it is software running on an ordinary computer. A pilot can train safely, and you can spin up many simulators without buying many real planes. A virtual machine gives code that same kind of safe, repeatable, isolated environment.

> [!tip] Why it matters
> - Portability: write or compile once, then run the same thing anywhere the VM exists.
> - Isolation: a crash or security problem inside one VM does not take down the host or other VMs.
> - Cloud computing: providers slice big physical servers into many VMs you can rent by the hour.

## Example
```bash
# Rent a virtual machine in the cloud, then connect to it like a real computer
aws ec2 run-instances --image-id ami-12345 --instance-type t3.micro
ssh user@my-new-vm.example.com
```
The server you log into is not a physical box you own; it is a VM carved out of a much larger machine.

## Diagram
```mermaid
flowchart TD
    A[Physical hardware] --> B[Host OS or hypervisor]
    B --> C[Virtual machine 1]
    B --> D[Virtual machine 2]
    C --> E[Guest OS and app]
    D --> F[Guest OS and app]
```

> [!warning] Common pitfalls
> - Confusing a VM with a [[Container]]: a VM emulates a whole computer (heavier, slower to start), while a container shares the host's operating system (lighter, faster).
> - Assuming VMs are free of overhead: emulating hardware costs memory and CPU, so a VM is slower than running on bare metal.
> - Forgetting that "the cloud server" is a virtual machine, not a special magic computer.

## Review
What are the two common flavors of virtual machine?::One emulates a whole computer so you can run an entire operating system inside it (system VM); the other runs portable program instructions like bytecode, e.g. the JVM (process VM). #flashcard
How does a VM differ from a container?::A VM emulates a whole computer and is heavier and slower to start, while a container shares the host operating system and is lighter and faster. #flashcard
Why do cloud providers rely on virtual machines?::They can slice one big physical server into many isolated VMs that customers rent by the hour, using hardware efficiently while keeping tenants separated. #flashcard

> [!info]- Learn more
> - [What Is a Virtual Machine (VM)? - IBM](https://www.ibm.com/think/topics/virtual-machines)
> - [Java virtual machine - Wikipedia](https://en.wikipedia.org/wiki/Java_virtual_machine)
> - [What is a Virtual Machine? - VMware](https://www.vmware.com/topics/virtual-machine)

## Connections
prerequisite:: [[Runtime]], [[Container]]
contrast:: [[Container]]

## Related concepts
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
