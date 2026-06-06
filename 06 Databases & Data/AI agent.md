---
title: "AI agent"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# AI agent

> [!abstract] In a nutshell
> A system that uses a model to plan and take actions toward a goal, often calling tools in a loop.

## What it is
A plain [[large language model]] only produces text. An **AI agent** wraps a model in a loop and gives it **tools**, so instead of just answering, it can *do* things: search the web, run code, call an API, or read a file. You give it a goal, and it figures out the steps to reach it.

The core idea is a repeating cycle: the model reasons about what to do next, picks a tool and uses it, observes the result, then decides the next step. It keeps looping until the goal is met or it decides it's done. This is often called the **agent loop**, and a popular version is "Reason + Act" (ReAct).

Think of a capable assistant you hand a goal to, like "book me a dinner reservation for Friday." They don't do it in one move. They check your calendar, search restaurants, call to confirm, and report back, adjusting as they learn. An AI agent works the same way, just with software tools instead of a phone.

> [!tip] Why it matters
> - Agents turn a passive text generator into something that can complete multi-step tasks on its own.
> - They power coding assistants, research bots, and automated workflows that go far beyond a single question and answer.
> - Because they take real actions, they raise real questions about safety, permissions, and oversight.

## Example
A simplified agent loop in pseudocode:

```python
goal = "Find the cheapest flight to Tokyo next week"
while not done:
    thought = model.reason(history)        # decide next step
    action  = model.choose_tool(thought)   # e.g. search_flights(...)
    result  = run_tool(action)             # actually call the tool
    history.append(result)                 # remember what happened
    done = model.is_goal_met(history)
```

The model thinks, acts, and observes in a loop until the goal is satisfied.

## Diagram
```mermaid
flowchart LR
    A[Goal] --> B[Reason about next step]
    B --> C[Choose and call a tool]
    C --> D[Observe result]
    D --> E{Goal met?}
    E -->|No| B
    E -->|Yes| F[Return answer]
```

> [!warning] Common pitfalls
> - Giving an agent powerful tools without guardrails, so a wrong step has real consequences.
> - Loops that never terminate because the agent can't tell it's finished. Always set a step or time limit.
> - Trusting agent output blindly. The underlying model can still [[hallucination|hallucinate]] reasoning or facts.
> - Overusing agents for simple tasks a single prompt would handle faster and cheaper.

## Review
What is an AI agent?::A system that uses a model to plan and take actions toward a goal, often calling tools in a loop. #flashcard
What is the agent loop?::The repeating cycle of reason, act with a tool, observe the result, and decide the next step. #flashcard
What does ReAct stand for?::Reason plus Act, a common pattern where the agent alternates thinking and using tools. #flashcard

## Related concepts
- [[Large language model]] — the reasoning engine at an agent's core.
- [[Prompt]] — how the goal and instructions are given to the model.
- [[Hallucination]] — a risk that agents inherit from their underlying model.
- [[Model]] — the trained system the agent is built around.

> [!info]- Learn more
> - [What Are AI Agents? | IBM](https://www.ibm.com/think/topics/ai-agents)
> - [What Is the AI Agent Loop? | Oracle](https://blogs.oracle.com/developers/what-is-the-ai-agent-loop-the-core-architecture-behind-autonomous-ai-systems)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
