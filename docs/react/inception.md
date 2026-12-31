---
title: "Introduction to React and React elements"
description: "Create an element and render it into a browser page with React DOM."
---

# Introduction to React and React elements { #01-react-inception }

*01 - React Inception*

*Background · [First-class functions](../javascript/first-class-functions.md)*

## Render a heading in a browser

Save this as `index.html` and open it in a browser with an internet connection. This first exercise uses the React 18 browser builds so you can start without a build tool. The [Parcel lesson](ignition.md) switches to React 19 and modules.

```html title="index.html"
<!doctype html>
<html lang="en">
  <head><meta charset="utf-8"><title>First React page</title></head>
  <body>
    <div id="root">Loading…</div>
    <script crossorigin src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <script>
      const heading = React.createElement("h1", { id: "title" }, "Hello from React");
      const root = ReactDOM.createRoot(document.getElementById("root"));
      root.render(heading);
    </script>
  </body>
</html>
```

When the scripts load, the heading “Hello from React” replaces the loading text.

### Why use a CDN?

A content delivery network (CDN) serves files from distributed locations. Here it supplies the two scripts. The `crossorigin` attribute requests them using CORS so the browser can report detailed script errors when the server allows it.

## Difference between React and React-DOM

| React                 | React-DOM                   |
| :-----------------    | :-------------------------- |
| A JavaScript library for building user interfaces | A package that connects React to the browser's DOM  |
| Contains core functionality and component logic | Handles rendering React components in web browsers |


!!! tip
    React defines *what* to render, while React-DOM handles *how* to render it in the browser.

## What does the first program do?

1. `React.createElement` describes the heading, its attributes and its text.
2. `ReactDOM.createRoot` connects React to the existing container.
3. `root.render` asks React to display the heading there.

## Create nested elements (with sibling elements)

Replace the contents of the final script with this example.

```js
const heading = React.createElement('div', { id: "parent" },
    React.createElement("div", { id: "child" },
        [
            React.createElement("h1", { key: "intro" }, "Hello from React"),
            React.createElement("h2", { key: "subtitle" }, "This is h2 title")
        ]
    )
);

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(heading);
```

## What happens to the loading text?

The first render into a root created by `createRoot` replaces the container’s existing children. If the server already rendered the React app and you want to reuse that markup, look into `hydrateRoot`.

## What is the difference between a framework and a library?

**1. Library**
  - A library provides a set of helper functions/objects/modules which your application code calls for specific functionality.
  - Libraries typically focus on a narrow scope (e.g., strings, IO, sockets), so their APIs tend to be smaller and require fewer dependencies.

**2. Framework**
  - A framework, on the other hand, has defined open or unimplemented functions or objects which the user writes to create custom applications.
  - Because a framework is itself an application, it has a wider scope and includes almost everything necessary to make a user application according to specific needs.

**Key Differences:**
- When you use a library, you are in control of the application's flow.
- When you use a framework, the framework controls the application's flow.
- The framework dictates the architecture and how the application is structured, and you fill in the details within that structure.
- For example, a web framework will often handle routing, middleware, and request processing, and you define the specific actions for your application within that structure.
- In a library, you decide when and where to call library functions.
- For example, you might use a library to perform specific tasks like handling HTTP requests, manipulating data, or creating UI components.

## Why is React named "React"?

React got its name because of its core feature: it **reacts** to changes in data.

Key points that justify its name:
- It **reacts** to state changes automatically
- It **reacts** to user interactions promptly
- It **reacts** and updates only the necessary components in the DOM

As stated by Jordan Walke (React's creator):
> *"The name 'React' was chosen because the library was built to help developers build user interfaces that can quickly react to changes in data."*

This reactive nature makes it efficient because:
1. It updates quickly when data changes
2. It only re-renders components that need to change
3. It responds immediately to user actions

## Real DOM vs Virtual DOM

#### Real DOM
- The actual HTML structure of a webpage
- Direct representation of the web page in the browser
- Changes are immediately reflected on the webpage
- Updating is slower as it refreshes the entire DOM

#### Virtual DOM
- A lightweight copy of the Real DOM in memory
- Acts as a blueprint of the actual webpage
- Changes happen in two steps:
  1. First updates the Virtual DOM
  2. Then syncs changes with Real DOM
- More efficient because:
  - Only updates what's necessary
  - Reduces unnecessary re-rendering
  - Batches multiple changes together

#### Key Benefit
The Virtual DOM improves performance by minimizing direct manipulation of the Real DOM, making React applications faster and more efficient.

## When does React sync Virtual DOM with Real DOM?

React follows a process called **reconciliation** to sync changes, which happens in the following steps:

1. **Trigger**: When state or props change

2. **Process**:
   - Creates new Virtual DOM
   - Compares with previous Virtual DOM (Diffing)
   - Identifies necessary changes

3. **Batch Updates**:
   - Collects multiple changes
   - Groups them together
   - Updates Real DOM efficiently

4. **Timing**:
   - After user interactions (clicks, typing)
   - When state updates complete
   - During asynchronous operations

This process ensures efficient updates by minimizing direct manipulation of the Real DOM.

## Check your understanding

What should you check when the root container is missing?

??? success "Show answer"
    Match the HTML element’s ID to the selector and make sure the element exists before calling `createRoot`.

## Continue learning

- Next lesson · [Setting up React with Parcel](ignition.md)
- All lessons · [React learning path](index.md)
- Related · [JavaScript execution contexts](../javascript/how-javascript-works.md)
