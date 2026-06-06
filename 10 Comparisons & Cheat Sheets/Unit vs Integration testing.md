---
title: "Unit vs Integration testing"
tags: ["comparison", "type/comparison", "topic/testing"]
status: new
level: intermediate
---

# Unit vs Integration testing

> A [[Unit test]] checks one small piece of code in isolation, while an [[Integration test]] checks that several pieces work correctly together.

## TL;DR
Reach for a [[Unit test]] to verify a single function or class quickly in isolation; reach for an [[Integration test]] to verify that modules, services, or a [[Database]] cooperate as expected.

## Side by side
| Aspect | [[Unit test]] | [[Integration test]] |
| --- | --- | --- |
| Scope | One function or class | Multiple components together |
| Dependencies | Mocked or stubbed | Real or near-real |
| Speed | Very fast | Slower |
| Isolation | Fully isolated | Crosses boundaries |
| Failure clarity | Points to exact code | Points to an interaction |
| Setup cost | Low | Higher |
| Best fit | Logic and edge cases | Wiring and contracts |

## When to use which
- **Choose [[Unit test]] when** … you want fast feedback, are testing isolated logic and edge cases, or are driving design with [[Test-driven development]].
- **Choose [[Integration test]] when** … you need to confirm components talk to each other correctly, such as code plus a [[Database]] or external [[API]].

## Related
- [[Unit test]]
- [[Integration test]]
- [[Test-driven development]]
- Mock

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
