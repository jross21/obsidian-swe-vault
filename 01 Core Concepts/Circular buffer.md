---
title: "Circular buffer"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Circular buffer

> [!abstract] In a nutshell
> A fixed-size buffer that wraps around to the beginning when full, ideal for streaming data.

## What it is
A circular buffer (also called a ring buffer) is a fixed-size block of storage treated as if its two ends were joined into a loop. Writing past the last slot wraps around to the first slot, so the buffer never grows — it just keeps cycling through the same space.

It tracks two positions: a write pointer (where the next item goes in) and a read pointer (where the next item comes out). When either pointer reaches the end, it wraps back to the start using the modulo (%) operation. Because nothing ever shifts, adding and removing items are both O(1).

Imagine a circular conveyor belt at a sushi restaurant with a fixed number of plates. New dishes are placed on the belt as old ones are taken off; when you run out of room, the oldest plate gets replaced. The belt never gets longer — it just loops.

> [!tip] Why it matters
> - Perfect for streaming audio, video, and sensor data where a steady flow passes through fixed memory.
> - Used in logging where you only want to keep the most recent N entries.
> - No reallocation or shifting means predictable, real-time performance — great for embedded systems.
> - Common as the backbone of producer-consumer queues.

## Example
```python
class RingBuffer:
    def __init__(self, size):
        self.buf = [None] * size
        self.size = size
        self.head = 0   # next write
    def add(self, x):
        self.buf[self.head] = x
        self.head = (self.head + 1) % self.size  # wrap around

rb = RingBuffer(3)
for x in [1, 2, 3, 4]:
    rb.add(x)
print(rb.buf)   # [4, 2, 3] -> the 4 overwrote the oldest slot
```
Once full, new writes overwrite the oldest data instead of growing the buffer.

## Diagram
```mermaid
flowchart LR
    S0[Slot 0] --> S1[Slot 1]
    S1 --> S2[Slot 2]
    S2 --> S3[Slot 3]
    S3 -->|wraps back| S0
    W[Write pointer] -.-> S2
    R[Read pointer] -.-> S0
```

> [!warning] Common pitfalls
> - Distinguishing "full" from "empty" is tricky when head and tail meet — often a count or one wasted slot is used.
> - Overwriting unread data when the buffer fills, silently losing items if the reader falls behind.
> - Off-by-one errors in the wrap-around modulo math.
> - Forgetting concurrency safety when one thread writes and another reads.

## Review
What happens when a circular buffer fills up?::New writes wrap around and overwrite the oldest data. #flashcard
What math keeps the buffer looping?::The modulo operation on the index, wrapping it back to the start. #flashcard
Name a typical use for a circular buffer.::Streaming audio or video, or keeping the most recent N log entries. #flashcard

## Related concepts
- [[Queue]] — a circular buffer often implements a fixed-size FIFO queue.
- Buffer — the general idea of temporary holding storage.
- [[Array]] — the contiguous memory a ring buffer is built on.
- [[Deque]] — a circular buffer can back a double-ended queue.
- [[Concurrency]] — ring buffers are popular in producer-consumer setups.

> [!info]- Learn more
> - [Circular buffer — Wikipedia](https://en.wikipedia.org/wiki/Circular_buffer)
> - [Circular Buffer — Baeldung on Computer Science](https://www.baeldung.com/cs/circular-buffer)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
