---
title: "CDN (Content Delivery Network)"
aliases: ["CDN (Content Delivery Network)", "Content Delivery Network"]
tags: ["architecture/infrastructure", "type/concept", "topic/devops"]
category: "Architecture & Systems"
sub-category: "Infrastructure"
status: new
level: intermediate
---

# CDN

> [!abstract] In a nutshell
> A network of servers spread around the globe that store copies of your content close to wherever your users are.

## What it is
A CDN (Content Delivery Network) is a fleet of servers placed in many cities and countries around the world. When someone visits your website, instead of fetching images, videos, and files from your one main [[Server]] (which might be far away), they get those files from a nearby CDN server. Less distance to travel means the page loads faster.

The CDN works by [[Caching]] — keeping copies of your files on its servers. The first time content is requested in a region, the CDN grabs it from your main server and stores it locally; after that, nearby visitors get the cached copy instantly. This also takes a huge load off your own server, since the CDN handles most of the traffic.

Think of it like a popular book. Instead of everyone in the world ordering it from a single warehouse in one country, copies are stocked in local libraries everywhere. You just walk to your neighborhood branch — faster for you, and the central warehouse isn't overwhelmed.

> [!tip] Why it matters
> - Makes sites load fast for users no matter where they are in the world.
> - Reduces load on your origin server, so it can handle more visitors.
> - Improves reliability — if your main server is busy, the CDN keeps serving cached content.
> - Especially important for [[Frontend]] assets like images, videos, and stylesheets.

## Example
A site uses Cloudflare or Fastly as its CDN. A visitor in Tokyo loads the homepage logo from a Cloudflare server in Tokyo, while a visitor in Berlin gets the same logo from a Berlin server — both fast, neither hitting the origin server in Virginia.

## Diagram
```mermaid
flowchart LR
    User[User in Tokyo] --> Edge[Nearby CDN server]
    Edge -->|Cache hit| User
    Edge -->|Cache miss| Origin[Origin server]
    Origin -->|Fetch and store copy| Edge
    Edge -->|Serve and cache| User
```

> [!warning] Common pitfalls
> - Forgetting that cached content can be stale — updating a file may not show up until the CDN cache expires or is cleared ("purged").
> - Caching things that shouldn't be cached, like personalized or private user data.
> - Assuming a CDN speeds up everything — it mainly helps static files, not dynamic, per-user responses.

## Review
How does a CDN make websites load faster?::It stores cached copies of content on servers spread worldwide, so users fetch files from a nearby edge server instead of a distant origin, reducing travel distance. #flashcard
What happens on a cache miss versus a cache hit in a CDN?::On a miss the edge server fetches the content from the origin and stores a copy; on a hit it serves the locally cached copy instantly. #flashcard
What kind of content does a CDN mainly help with, and why is staleness a risk?::It mainly speeds up static assets (images, videos, stylesheets); cached copies can become stale until the cache expires or is purged. #flashcard

> [!info]- Learn more
> - [What is a CDN? - Cloudflare Learning Center](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/)
> - [What is a CDN? - AWS](https://aws.amazon.com/what-is/cdn/)

## Related concepts
- [[Caching]] — Storing the result of expensive work so it can be reused instead of recomputed.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
