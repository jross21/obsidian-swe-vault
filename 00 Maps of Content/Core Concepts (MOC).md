---
title: "Core Concepts (MOC)"
tags: [moc]
category: "Core Concepts & Terms"
---

# Core Concepts

> Map of Content for the **Core Concepts & Terms** category — 178 concepts.

Back to [[Home]] · Browse the others from there.

## Fundamentals
- [[Algorithm]] — A step-by-step procedure for solving a problem or completing a task.
- [[Array]] — An ordered collection of items stored under one name and accessed by position (index).
- [[Boolean]] — A value that is either true or false.
- [[Conditional]] — Code that runs only when a condition is true, choosing between paths.
- [[Data structure]] — A way of organizing data in memory so it can be used efficiently.
- [[Data type]] — The kind of value something is: number, text (string), true/false (boolean), list, etc.
- [[Function]] — A reusable, named block of code that takes inputs and (often) returns an output.
- [[Hash map]] — A collection that stores values by a unique key for near-instant lookup.
- [[Loop]] — Code that repeats while a condition holds or for each item in a collection.
- [[Operator]] — A symbol that performs an action on values: math (+ -), comparison (> ==), or logic (and/or).
- [[Parameter]] — Parameters are the named inputs a function expects; arguments are the actual values you pass in.
- [[Programming language]] — A formal set of words and rules used to write instructions a computer can carry out.
- [[Return value]] — The result a function hands back to whoever called it.
- [[Semantics]] — What the code actually means and does, as opposed to how it's spelled (syntax).
- [[Source code]] — The human-readable text a programmer writes using a programming language.
- [[Syntax]] — The grammar rules of a language: where commas, brackets, and keywords go.
- [[Variable]] — A named box that stores a piece of data your program can read and change.

## OOP
- [[Abstraction]] — Hiding complex details behind a simple interface so you only deal with what matters.
- [[Class]] — A blueprint that defines what data and behavior its objects will have.
- [[Encapsulation]] — Bundling data with the methods that use it, and hiding internal details.
- [[Inheritance]] — A class can reuse and extend the data/behavior of another class.
- [[Object]] — A bundle of related data (properties) and behavior (methods) treated as one thing.
- [[Polymorphism]] — The ability for different classes to be used through the same interface.

## Translation
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Interpreter]] — A tool that reads and executes source code line by line at runtime, without a separate compile step.
- [[JIT]] — Compiling code to machine code on the fly while the program runs, instead of fully ahead of time.
- [[Machine code]] — The raw 1s and 0s the CPU directly executes.
- [[Transpiler]] — A compiler that converts one high-level language into another high-level language.

## Execution
- [[Asynchronous vs synchronous]] — Synchronous waits for each step to finish; asynchronous starts work and continues without waiting.
- [[Concurrency]] — Structuring a program so multiple tasks make progress in overlapping time periods.
- [[Garbage collection]] — Automatic cleanup of memory no longer in use, done by the runtime.
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[Parallelism]] — Actually running multiple tasks at the same instant on multiple CPU cores.
- [[Pointer]] — A value that points to where data lives in memory rather than holding the data itself.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.
- [[Thread]] — A process is a running program with its own memory; a thread is a lighter unit of work inside a process.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.

## Interfaces
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[SDK]] — A bundle of tools, libraries, docs, and code samples for building on a specific platform.

## Code reuse
- [[Dependency]] — External code your project relies on to work.
- [[Framework]] — A larger, opinionated structure that runs your code within its rules ('inversion of control').
- [[Library]] — A collection of prewritten code you call when you need it; you stay in control of the flow.
- [[Module]] — A single file or unit of code grouping related functions, kept separate for organization.
- [[Namespace]] — A container that keeps names (variables, functions) from colliding with identically named ones elsewhere.
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.

## Techniques
- [[Closure]] — A function that remembers variables from where it was created, even after that context is gone.
- [[Mutability]] — Whether a value can be changed after creation (mutable) or not (immutable).
- [[Recursion]] — When a function calls itself to solve smaller versions of the same problem.
- [[Scope]] — The region of code where a given variable exists and can be used.

## Typing
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).
- [[Strongly vs weakly typed]] — Strongly typed languages resist mixing types without explicit conversion; weakly typed ones convert freely.
- [[Type inference]] — The compiler figures out a variable's type automatically without you writing it.

## Paradigms
- [[Functional programming]] — Building software from pure functions that avoid changing shared state.
- [[Imperative vs declarative]] — Imperative says HOW to do something step by step; declarative says WHAT result you want.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.
- [[Pure function]] — A function that always gives the same output for the same input and changes nothing outside itself.
- [[Side effect]] — Anything a function does beyond returning a value, like writing a file or changing a global variable.

## Practices
- [[Boilerplate]] — Repetitive setup code you must write to get something working, with little unique logic.
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[Debugging]] — The process of finding, understanding, and fixing bugs.
- [[Edge case]] — An unusual or extreme input that can break otherwise-working code.
- [[Exception]] — A controlled way for code to signal and respond to problems instead of just crashing.
- [[Pseudocode]] — Informal, plain-language sketch of logic, not meant to run.
- [[Refactoring]] — Restructuring existing code to make it cleaner without changing what it does.
- [[Technical debt]] — The future cost of taking shortcuts now instead of doing it cleanly.

## Concepts
- [[Caching]] — Storing the result of expensive work so it can be reused instead of recomputed.
- [[Encryption vs encoding vs hashing]] — Encryption hides data reversibly with a key; encoding reformats data (not secret); hashing is one-way.
- [[Environment variable]] — A value stored outside your code that your program reads at runtime, often for config or secrets.
- [[Hashing]] — Turning data into a fixed-size fingerprint via a one-way function.
- [[License]] — The legal terms governing how software can be used, modified, and shared.
- [[Open source]] — Software whose source code is freely available to view, use, and often modify.
- [[Regular expression]] — A compact pattern language for finding and matching text.
- [[Serialization]] — Converting in-memory data into a format that can be saved or sent (and back again = deserialization).
- [[State]] — The current data a program or component holds at a moment in time.
- [[Stateful vs stateless]] — Stateful remembers data between interactions; stateless treats each request fresh with no memory.

## Data structures
- [[Abstract data type]] — A description of a data structure by what it does (its operations), independent of how it's implemented.
- [[AVL tree]] — A self-balancing binary search tree that rotates nodes to keep its height small.
- [[B-tree]] — A balanced tree that keeps data sorted with many children per node, the backbone of database indexes.
- [[Binary tree]] — A tree where every node has at most two children, often used for fast searching and sorting.
- [[Bloom filter]] — A space-efficient probabilistic structure that tells you if an item is 'possibly present' or 'definitely not'.
- [[Circular buffer]] — A fixed-size buffer that wraps around to the beginning when full, ideal for streaming data.
- [[Deque]] — A double-ended queue where you can add and remove items from both the front and the back.
- [[Graph]] — A set of nodes connected by edges, used to model networks like maps, social graphs, or dependencies.
- [[Hash set]] — A collection of unique items backed by a hash table, giving near-instant membership checks.
- [[Heap]] — A tree-based structure that always keeps the smallest (or largest) item easy to reach, powering priority queues.
- [[Linked list]] — A chain of nodes where each node holds a value and a pointer to the next node.
- [[Priority queue]] — A queue where each item has a priority and the highest-priority item is always served first.
- [[Queue]] — A first-in, first-out (FIFO) collection where items are added at the back and removed from the front.
- [[Red-black tree]] — A self-balancing binary search tree using color rules, common in language standard libraries.
- [[Set]] — A collection of unique items with no duplicates and no guaranteed order.
- [[Skip list]] — A layered linked list with express lanes that gives fast search without a tree's complexity.
- [[Stack]] — A last-in, first-out (LIFO) collection where you add and remove items only from the top.
- [[Tree]] — A hierarchical structure of nodes with a root, parents, and children, like a family tree or folder layout.
- [[Trie]] — A tree of characters used to store and search words efficiently, like an autocomplete dictionary.

## Algorithms & complexity
- [[A search]] — A shortest-path algorithm that uses a heuristic to search toward the goal faster, common in games and maps.
- [[Backtracking]] — A trial-and-error technique that builds solutions incrementally and undoes choices that don't work out.
- [[Big-O notation]] — A shorthand for how an algorithm's running time or memory grows as the input gets bigger.
- [[Binary search]] — A fast way to find an item in a sorted list by repeatedly halving the search range.
- [[Breadth-first search]] — Exploring a graph or tree level by level, visiting all neighbors before going deeper.
- [[Depth-first search]] — Exploring a graph or tree by going as deep as possible down one path before backtracking.
- [[Dijkstra's algorithm]] — A classic algorithm for finding the shortest path from one node to all others in a weighted graph.
- [[Divide and conquer]] — Solving a problem by splitting it into smaller subproblems, solving those, and combining the results.
- [[Dynamic programming]] — Solving a big problem by breaking it into overlapping subproblems and reusing their answers.
- [[Greedy algorithm]] — An approach that makes the locally best choice at each step, hoping it leads to a good overall result.
- [[Memoization]] — Caching the result of a function call so repeated calls with the same input are instant.
- [[Merge sort]] — A stable, predictable sorting algorithm that splits, sorts, and merges halves.
- [[Quicksort]] — A fast, in-place sorting algorithm that partitions data around a pivot and recurses.
- [[Sliding window]] — A technique that maintains a moving range over data to compute results efficiently without recomputing.
- [[Sorting algorithm]] — A method for arranging items into order, such as bubble sort, merge sort, or quicksort.
- [[Space complexity]] — How much extra memory an algorithm needs as its input grows.
- [[Time complexity]] — How the number of steps an algorithm takes scales with the size of its input.
- [[Topological sort]] — An ordering of tasks so that every dependency comes before the things that need it.
- [[Two pointers]] — A technique that uses two indices moving through a sequence to solve problems in one pass.
- [[Union-Find]] — A data structure/algorithm for tracking which elements belong to the same group, with near-constant merges.

## More concepts
- [[Abstraction layer]]
- [[Assembly]]
- [[Base64]]
- [[Callback]]
- [[Code smell]]
- [[Codebase]]
- [[Config]]
- [[Control flow]]
- [[Convention]]
- [[CPU]]
- [[Defensive coding]]
- [[Dependency hell]]
- [[DRY]]
- [[Event loop]]
- [[Import]]
- [[Interface]]
- [[Logic error]]
- [[Parser]]
- [[Parsing]]
- [[Promise]]
- [[Proprietary]]
- [[Registry]]
- [[Scaffolding]]
- [[Secrets]]
- [[Security]]
- [[Stack trace]]
- [[String]]
- [[Try]]
- [[Twelve-factor]]

## Number systems & encoding
- [[ASCII]] — An early standard that maps English letters, digits, and symbols to numbers 0-127.
- [[Binary number]] — A way of writing numbers using only 0s and 1s, the base-2 system computers use internally.
- [[Bitwise operation]] — An operation that manipulates the individual bits of a value, like AND, OR, XOR, and shifts.
- [[Endianness]] — The order in which a computer stores the bytes of a multi-byte value (big-endian vs little-endian).
- [[Hexadecimal]] — A base-16 number system (0-9 then A-F) used as a compact, human-friendly way to write binary.
- [[Two's complement]] — The standard scheme for representing negative integers in binary so addition just works.
- [[Unicode]] — A universal standard that assigns a unique number to every character in every writing system, plus emoji.
- [[UTF-8]] — The dominant way to encode Unicode text as bytes, using 1-4 bytes per character and staying compatible with ASCII.

## Concurrency
- [[Async]] — Syntax that lets you write non-blocking asynchronous code that reads like ordinary step-by-step code.
- [[Atomic operation]] — An operation that completes fully or not at all, with no other thread seeing a half-done state.
- [[Deadlock]] — A standstill where two or more threads each wait forever for a resource the other holds.
- [[Lock]] — A mechanism that prevents multiple threads from changing shared data at the same time.
- [[Mutex]] — A lock that ensures only one thread at a time can access a shared resource.
- [[Race condition]] — A bug where the outcome depends on the unpredictable timing of concurrent operations.
- [[Semaphore]] — A counter-based signal that limits how many threads can use a resource at once.
- [[Thread pool]] — A reusable set of worker threads that take jobs from a queue, avoiding the cost of creating threads repeatedly.

## Systems & OS
- [[CPU cache]] — Tiny, ultra-fast memory on the processor that stores recently used data to avoid slow trips to RAM.
- [[File system]] — How an operating system organizes, names, and stores files and directories on a disk.
- [[Kernel]] — The core of an operating system that manages hardware, memory, and processes.
- [[Paging]] — The OS technique of moving fixed-size blocks of memory between RAM and disk to support virtual memory.
- [[Scheduler]] — The OS component that decides which process or thread runs on the CPU and when.
- [[System call]] — The controlled way a program asks the operating system kernel to do something privileged, like read a file.
- [[Virtual memory]] — An abstraction that gives each program its own large, private address space backed by RAM and disk.

## Language & types
- [[Currying]] — Turning a function of many arguments into a chain of functions that each take one argument.
- [[Enum]] — A type with a fixed set of named values, like Color = Red | Green | Blue.
- [[Generics]] — A way to write code that works with any type while keeping type safety, like a List of T.
- [[Higher-order function]] — A function that takes other functions as arguments or returns a function.
- [[Iterator]] — An object that lets you step through the items of a collection one at a time.
- [[Null safety]] — Language features that prevent the classic crash of using a value that is null/undefined.
- [[Ownership and borrowing]] — Rust's memory-safety model where each value has one owner and references are checked at compile time.
- [[Pass by reference vs value]] — Whether a function gets a copy of an argument (value) or a handle to the original (reference).
- [[Pattern matching]] — A language feature for branching on the shape or contents of data, more powerful than a basic switch.
- [[Struct]] — A lightweight type that groups related fields together, often stored by value.

