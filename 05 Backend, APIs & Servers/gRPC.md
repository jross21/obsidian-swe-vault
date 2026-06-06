---
title: "gRPC"
aliases: []
tags: ["backend/api-style", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "API style"
status: new
level: intermediate
---

# gRPC

> [!abstract] In a nutshell
> A fast, contract-based way for services to call each other, using compact binary messages instead of text.

## What it is
gRPC is a framework that lets one program call a function on another program running somewhere else, as if it were a local function call. You define the available functions and their inputs and outputs in a contract file, and gRPC handles the messy details of sending the request across the network and getting the answer back.

The trick to its speed is the format. Instead of sending human-readable text like [[JSON]], gRPC packs data into a compact binary format called Protocol Buffers (Protobuf) and ships it over the modern HTTP/2 protocol. Smaller messages plus an efficient transport means it's faster and lighter than a typical text [[REST API]].

Think of it like ordering from a restaurant with a fixed numbered menu. Instead of writing out "I'd like the grilled cheese sandwich with extra cheese please," you just say "number 4, extra 7." Both sides agreed on the menu ahead of time, so the order is tiny and unambiguous.

> [!tip] Why it matters
> - **Speed and size** — binary messages over HTTP/2 are smaller and faster than JSON over HTTP/1.1.
> - **Strong contracts** — the `.proto` file defines exactly what each service expects, catching mistakes early.
> - **Microservices** — popular for internal service-to-service communication where performance matters.
> - **Streaming** — supports sending a stream of messages in either or both directions.

## Example
A tiny gRPC service definition in a `.proto` file:

```protobuf
service Greeter {
  rpc SayHello (HelloRequest) returns (HelloReply);
}

message HelloRequest { string name = 1; }
message HelloReply  { string message = 1; }
```

This contract generates client and server code in many languages, so a service can call `SayHello` like a normal function.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Stub as Generated stub
    participant Server
    Client->>Stub: SayHello name Alice
    Stub->>Server: binary request over HTTP/2
    Server-->>Stub: binary reply
    Stub-->>Client: HelloReply message
```

> [!warning] Common pitfalls
> - Expecting browsers to call gRPC directly; they need a proxy like gRPC-Web because of HTTP/2 limits.
> - Forgetting that binary messages aren't human-readable, making debugging harder than with JSON.
> - Breaking the contract by reusing or renumbering fields in the `.proto` file, which corrupts compatibility.
> - Choosing gRPC for a simple public API where a familiar REST interface would serve clients better.

## Review
What format does gRPC use for messages instead of text?::Protocol Buffers (Protobuf), a compact binary format. #flashcard
What transport protocol does gRPC run on?::HTTP/2. #flashcard
What is the main place gRPC shines?::Fast service-to-service communication, especially in microservices. #flashcard

## Related concepts
- [[REST API]] — the text-based alternative gRPC competes with.
- [[JSON]] — the human-readable format gRPC replaces with binary Protobuf.
- [[Microservices]] — architecture where gRPC's speed is especially useful.
- [[API]] — the broader idea of programs talking to each other.
- [[Serialization]] — turning data into a format that can travel over the network.

> [!info]- Learn more
> - [Introduction to gRPC (official docs)](https://grpc.io/docs/what-is-grpc/introduction/)
> - [gRPC (Wikipedia)](https://en.wikipedia.org/wiki/GRPC)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
