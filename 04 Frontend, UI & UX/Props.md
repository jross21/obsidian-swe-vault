---
title: "Props"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Props

> [!abstract] In a nutshell
> Props are the named pieces of data a parent UI component passes down to a child so the child can configure and render itself.

## What it is
In modern frontend frameworks like [[React]], the screen is built out of small reusable pieces called Components (a button, a card, a profile picture). "Props" — short for "properties" — are how one component hands data to another. The parent says "render this child, and here is the information it needs," and the child reads that information to decide what to show.

Props work almost exactly like arguments to a function. Just as `greet("Alice")` lets you reuse one function with different inputs, `<Avatar name="Alice" size={48} />` lets you reuse one component with different inputs. A key rule: props are read-only. A child receives them but is not allowed to change them — data flows one direction, down the tree.

Think of props like the order ticket a waiter clips up for the kitchen. The ticket says "burger, no onions, extra cheese." The kitchen (the child component) reads the ticket and produces exactly that dish, but it never scribbles on the ticket to change the order — that is the customer's job (the parent).

> [!tip] Why it matters
> - They make components **reusable**: one `Button` component can be a "Save" button or a "Cancel" button depending on the props you pass.
> - They create **predictable data flow**: because data only moves downward and props can't be edited by the child, it's easy to reason about where a value came from.
> - They are the main way components **communicate** in a UI built from many small pieces.

## Example
```jsx
// Parent passes props down
function App() {
  return <Greeting name="Alice" age={30} />;
}

// Child reads them via the props object (destructured here)
function Greeting({ name, age }) {
  return <p>Hello {name}, you are {age} years old.</p>;
}
// Renders: "Hello Alice, you are 30 years old."
```
`name` and `age` are props; the child only reads them, never reassigns them.

## Diagram
```mermaid
flowchart TD
  P[Parent component] -->|name and age| C[Child component]
  C --> R[Rendered output on screen]
```

> [!warning] Common pitfalls
> - **Trying to change a prop inside the child.** Props are read-only; if a value needs to change, use [[State]] instead and let the parent own it.
> - **Confusing props with state.** Props come from outside (the parent); state is data a component owns and manages itself.
> - **Prop drilling.** Passing the same prop through many layers just to reach a deep child gets messy; tools like context exist to avoid it.
> - **Forgetting a default.** If a prop might be missing, give it a sensible default so the component doesn't break.

## Review
What are props in a UI framework?::Named pieces of read-only data passed from a parent component down to a child to configure it. #flashcard
Can a child component modify the props it receives?::No, props are read-only; the child reads them but must not change them. #flashcard
How are props similar to function arguments?::Both let you reuse one definition with different inputs passed in from outside. #flashcard

## Related concepts
- Components — the reusable UI pieces that send and receive props
- [[State]] — data a component owns and can change, unlike props
- [[React]] — a popular framework built around components and props
- Declarative Programming — describing what the UI should look like given its props

> [!info]- Learn more
> - [Passing Props to a Component – React](https://react.dev/learn/passing-props-to-a-component)
> - [React Props – W3Schools](https://www.w3schools.com/react/react_props.asp)
> - [How props are passed to components in React – LogRocket](https://blog.logrocket.com/how-props-passed-components-react/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
