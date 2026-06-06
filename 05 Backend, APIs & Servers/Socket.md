---
title: "Socket"
aliases: []
tags: ["backend/networking", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# Socket

> [!abstract] In a nutshell
> An endpoint for sending and receiving data over a network, identified by an IP address and port.

## What it is
A socket is one *end* of a network conversation — the doorway through which a program sends and receives data. When two computers talk over a network, each side opens a socket, and data flows between them. To your code, a socket usually looks like something you can write bytes into and read bytes out of.

What pins a socket down is the combination of an [[IP address]] (which machine) and a [[Port]] number (which program or service on that machine). The IP gets data to the right computer; the port gets it to the right application. Together they form the precise endpoint that data is addressed to.

Use an apartment-building analogy: the IP address is the street address of the building, and the port number is the specific apartment. A letter needs both to reach the right person. A socket is essentially "this exact apartment at this exact address" — the endpoint a message is delivered to.

> [!tip] Why it matters
> - Sockets are the basic plumbing under almost all network apps: web servers, chat, games, databases.
> - Understanding them demystifies how a browser actually reaches a server.
> - Many higher-level tools (HTTP libraries, [[WebSocket]]s) are built directly on sockets.
> - Knowing IP + port helps you debug connection problems ("connection refused on port 5432").

## Example
```python
import socket

# A tiny TCP client: connect to a server's socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("example.com", 80))   # IP/host + port 80 = the endpoint
s.sendall(b"GET / HTTP/1.0\r\n\r\n")
print(s.recv(1024))              # read the server's reply
s.close()
```
The `connect` line ties this socket to a remote endpoint (host + port); then you write and read bytes through it.

## Diagram
```mermaid
sequenceDiagram
    participant C as Client socket
    participant S as Server socket
    Note over S: listens on IP:port
    C->>S: connect to IP:port
    S-->>C: accept connection
    C->>S: send request bytes
    S-->>C: send response bytes
    C->>S: close
```

> [!warning] Common pitfalls
> - Confusing a socket with a port: a port is just a number, while a socket is the full endpoint plus the live connection.
> - Forgetting to close sockets, leaking resources until the program runs out of them.
> - Assuming a socket guarantees delivery — that depends on the protocol (TCP vs [[UDP]]).
> - Binding a server to a port already in use, causing "address already in use" errors.

## Review
What two pieces of information identify a socket?::An IP address (which machine) and a port number (which application on that machine). #flashcard
What is the difference between a port and a socket?::A port is just a number identifying a service, while a socket is the full endpoint (IP plus port) used to actually send and receive data. #flashcard

## Related concepts
- [[IP address]] — the machine half of a socket's identity.
- [[Port]] — the application half of a socket's identity.
- [[TCP]] — the reliable protocol most sockets use.
- [[WebSocket]] — a persistent two-way connection built on this idea.
- [[OSI model]] — sockets sit around the Transport layer.

> [!info]- Learn more
> - [Network socket - Wikipedia](https://en.wikipedia.org/wiki/Network_socket)
> - [What Is a Socket? - The Java Tutorials (Oracle)](https://docs.oracle.com/javase/tutorial/networking/sockets/definition.html)
> - [Difference between Socket and Port - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/difference-between-socket-and-port/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
