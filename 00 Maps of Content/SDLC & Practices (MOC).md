---
title: "SDLC & Practices (MOC)"
tags: [moc]
category: "SDLC & Practices"
---

# SDLC & Practices

> Map of Content for the **SDLC & Practices** category — 51 concepts.

Back to [[Home]] · Browse the others from there.

## Process
- [[Deployment]] — Releasing software to an environment where it runs (especially production).
- [[Requirements]] — A clear statement of what software must do and constraints it must meet.
- [[SDLC]] — The full process of building software: plan, design, build, test, deploy, maintain.

## Methodology
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Waterfall]] — A linear approach completing each phase fully before the next.

## Framework
- [[Kanban]] — A visual method managing work as cards moving across columns (To Do, Doing, Done).
- [[Scrum]] — An Agile framework using fixed sprints, defined roles, and regular ceremonies.

## Concept
- [[Backlog]] — The prioritized list of everything that might be built.
- [[Environment]] — Separate copies of a system for development, testing, and live use.
- [[Production]] — The live environment real users actually use.
- [[Sprint]] — A short, fixed time box (often 2 weeks) to complete a set of work.
- [[User story]] — A short, user-focused description of a feature ('As a user, I want...').
- [[Versioning]] — A numbering scheme (MAJOR.MINOR.PATCH) signaling the size of changes.

## Practice
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).
- [[Code review]] — Having teammates examine your code before it's merged.
- [[Documentation]] — Written explanations of how code or a system works and how to use it.
- [[Infrastructure as Code]] — Defining servers and infrastructure in version-controlled files instead of clicking dashboards.
- [[Monitoring]] — Tracking a live system's health, performance, and errors.
- [[Rollback]] — Reverting to a previous working version after a bad deploy.
- [[Standup]] — A brief daily meeting where the team syncs on progress and blockers.
- [[TDD]] — Writing tests before the code that makes them pass.
- [[Testing]] — Verifying that software works as intended through automated or manual checks.

## Discipline
- [[DevOps]] — A culture and toolset uniting development and operations to ship and run software smoothly.

## Testing
- [[Behavior-driven development]] — Writing tests as human-readable scenarios (given/when/then) shared with non-developers.
- [[End-to-end]] — A test that simulates a real user flow through the whole app.
- [[Fuzz testing]] — Feeding random or malformed input to a program to uncover crashes and security holes.
- [[Integration test]] — A test checking that multiple parts work correctly together.
- [[Load testing]] — Simulating heavy traffic to see how a system performs under expected and peak demand.
- [[Mocking]] — Replacing a real dependency with a fake during a test so you can isolate the code under test.
- [[Property-based testing]] — Testing that a property holds for many auto-generated inputs, instead of a few hand-picked cases.
- [[Regression testing]] — Re-running tests to make sure new changes didn't break previously working features.
- [[Test coverage]] — A measure of how much of your code is exercised by tests, usually as a percentage.
- [[Test pyramid]] — A guideline to have many fast unit tests, fewer integration tests, and few slow end-to-end tests.
- [[Unit test]] — An automated test checking one small piece of code in isolation.

## Operations
- [[Blue-green deployment]] — Releasing by switching traffic from the old version to an identical new environment, enabling instant rollback.
- [[Canary release]] — Rolling out a change to a small slice of users first to catch problems before a full release.
- [[Feature flag]] — A switch in code that turns a feature on or off without redeploying, used for safe, gradual rollouts.

## More concepts
- [[Quality]]
- [[Readme file]]
- [[Release]]

## SRE & operations
- [[Chaos engineering]] — Deliberately injecting failures into a system to find weaknesses before they cause real outages.
- [[Continuous delivery]] — Keeping software always in a releasable state so it can be shipped at any time with one click.
- [[Continuous deployment]] — Automatically releasing every change that passes tests to production, with no manual gate.
- [[Distributed tracing]] — Following a single request as it hops across many services to find where time or errors occur.
- [[Error budget]] — The allowed amount of unreliability before you must stop shipping features and focus on stability.
- [[GitOps]] — Managing infrastructure and deployments through Git, so the repo is the single source of truth.
- [[Postmortem]] — A blameless write-up after an incident that captures what happened and how to prevent it recurring.
- [[Runbook]] — A documented set of steps for handling a specific operational task or incident.
- [[SLA]] — A Service Level Agreement: a promise to customers about reliability, often with penalties if missed.
- [[SLI]] — A Service Level Indicator: the actual measured metric (like error rate) that an SLO is based on.
- [[SLO]] — A Service Level Objective: the internal reliability target a team aims to hit (e.g.

