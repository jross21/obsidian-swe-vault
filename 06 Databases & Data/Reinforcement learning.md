---
title: "Reinforcement learning"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Reinforcement learning

> [!abstract] In a nutshell
> Training an agent to make decisions by rewarding good actions and penalizing bad ones until it learns the best strategy.

## What it is
Reinforcement learning (RL) is a style of [[Machine learning]] where a learner, called an **agent**, figures things out by trial and error. Instead of being shown correct answers, the agent takes actions in an **environment**, sees what happens, and receives a **reward** — a number that says how good or bad that action was. Over many tries, it learns which actions lead to the biggest rewards over time.

The key difference from other approaches: there's no answer key. The agent isn't told "do this." It experiments, gets feedback, and gradually builds a strategy (called a **policy**) for choosing actions.

Think of training a dog. You can't explain the rules in words. Instead, when the dog sits on command you give a treat; when it ignores you, no treat. Over many repetitions, the dog learns that sitting brings rewards. The dog is the agent, your living room is the environment, and the treats are the rewards.

> [!tip] Why it matters
> - **Great for sequential decisions.** Use it when each choice affects future options — game playing, robotics, self-driving, trading.
> - **No labeled data required.** The environment supplies feedback through rewards, so you don't need a human-built answer set.
> - It powers famous breakthroughs like game-playing systems that beat world champions, and it's used to align large language models with human preferences.

## Example
Teaching an agent to escape a maze. Each step, it picks a direction and gets a reward:

```text
Reward design:
  reach the exit   -> +100
  hit a wall       ->  -5
  any normal step  ->  -1   (encourages finding a short path)

Episode 1:   wanders, hits walls, score = -180
Episode 500: takes a near-direct route, score = +88
```

By chasing higher total rewards across thousands of attempts, the agent discovers an efficient path nobody programmed directly.

## Diagram
```mermaid
flowchart LR
    A[Agent] -->|takes action| B[Environment]
    B -->|new state| A
    B -->|reward| A
    A -->|updates its policy| A
```

> [!warning] Common pitfalls
> - **Reward design is everything.** A poorly shaped reward leads the agent to "cheat" — maximizing the number without doing what you actually wanted (reward hacking).
> - **Exploration vs exploitation.** An agent that always repeats its best-known action may never discover a better one; balancing trying new things against sticking with what works is hard.
> - **Sample hungry.** RL often needs huge numbers of trials, which is costly or unsafe in the real world (hence simulators).
> - Confusing it with [[Supervised learning]] — RL learns from rewards over time, not from labeled examples.

## Review
What three pieces make up the core of reinforcement learning?::The agent, the environment, and the reward. #flashcard
What is the agent trying to maximize?::The total cumulative reward over time. #flashcard
What is the exploration-vs-exploitation tradeoff?::Choosing between trying new actions to discover better options versus repeating known good ones. #flashcard

## Related concepts
- [[Supervised learning]] — learns from labeled answers instead of rewards.
- [[Unsupervised learning]] — finds structure with no feedback at all.
- [[Machine learning]] — the umbrella field RL belongs to.
- [[Neural network]] — often used to represent the agent's policy.
- [[Fine-tuning]] — RL from human feedback is used to fine-tune language models.

> [!info]- Learn more
> - [Reinforcement Learning Basics: Agent, Environment, Rewards — Medium](https://medium.com/@bhatadithya54764118/day-62-reinforcement-learning-basics-agent-environment-rewards-306b8e7e555c)
> - [How to Make a Reward Function in Reinforcement Learning — GeeksforGeeks](https://www.geeksforgeeks.org/machine-learning/how-to-make-a-reward-function-in-reinforcement-learning/)
> - [Reinforcement Learning Explained: Core Concepts & Examples — IntuitionLabs](https://intuitionlabs.ai/articles/reinforcement-learning-explained)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
