---
title: "Webhook"
aliases: []
tags: ["backend/concept", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Webhook

> [!abstract] In a nutshell
> An automatic [[HTTP]] callback a service sends to your app when an event happens.

## What it is
A webhook is a way for one service to notify your app the moment something happens, without you having to keep asking. Instead of your app repeatedly calling an [[API]] to check "has anything changed yet?", you give the other service a URL, and when an event occurs it sends an [[HTTP]] request straight to that URL with the details.

The flow is reversed from a normal [[API]] call. Normally your app makes the request; with a webhook, the other service makes the request to you. That's why people sometimes call webhooks "reverse APIs" or "push notifications for servers."

Think of a webhook like leaving your phone number with a shop so they can text you the instant your order is ready, instead of you walking back to the counter every five minutes to ask. The shop reaches out to you when there's news.

> [!tip] Why it matters
> - Enables real-time reactions — your app responds the instant an event happens.
> - Avoids wasteful polling, where you'd otherwise call an [[API]] over and over just to check for changes.
> - Powers integrations between services: payments, deployments, chat messages, and more.

## Example
Stripe (a payments service) sends a webhook when a payment succeeds. Your [[Server]] exposes a URL to receive it:

```javascript
app.post("/webhooks/stripe", (req, res) => {
  const event = req.body;
  if (event.type === "payment_intent.succeeded") {
    fulfillOrder(event.data.object); // ship the goods
  }
  res.sendStatus(200); // tell Stripe you got it
});
```

When a customer pays, Stripe calls this URL automatically and your app reacts.

> [!warning] Common pitfalls
> - Not verifying the request is genuine — without a signature check, anyone could fake a webhook (a real [[Security]] risk).
> - Forgetting to return a quick success status; many services retry or disable webhooks that respond slowly or with errors.
> - Assuming webhooks arrive exactly once and in order — they can be duplicated or delayed, so handle them idempotently.

## Review
How does a webhook reverse the usual direction of an API call?::Normally your app makes the request; with a webhook the other service makes an HTTP request to a URL you provide when an event happens. #flashcard
Why are webhooks more efficient than polling?::They push data the instant an event occurs, avoiding the wasted requests of repeatedly calling an API just to check for changes. #flashcard
Why should webhook handlers be idempotent?::Webhooks can arrive duplicated or out of order, so the same event must be safe to process more than once. #flashcard

> [!info]- Learn more
> - [Webhook - Wikipedia](https://en.wikipedia.org/wiki/Webhook)
> - [What is a webhook? - Red Hat](https://www.redhat.com/en/topics/automation/what-is-a-webhook)

## Related concepts
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[Event-driven architecture]] — A design where components react to events rather than calling each other directly.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
