---
description: Rajan Dangi's notes on JavaScript, React, Node.js and PHP.
icon: material/home
hide:
  - navigation
  - toc
---

# Notes

I write these notes while I learn how a language or a tool works. Most have code you can run.

My projects, articles and contact details are on my main site, [rajandangi.com.np](https://rajandangi.com.np/).

## Topics

<div class="grid cards" style="grid-template-columns: repeat(auto-fit, minmax(min(100%, 22rem), 1fr))" markdown>

-   :material-language-javascript: **[JavaScript](javascript/index.md)**

    ---
    The call stack, scope, closures, `this`, promises and the event loop.

-   :material-react: **[React](react/index.md)**

    ---
    Components, hooks, routing, Redux and testing.

-   :simple-nodedotjs: **[Node.js](nodejs/index.md)**

    ---
    Modules, libuv, the event loop, the thread pool and HTTP servers.

-   :simple-php: **[PHP](php/index.md)**

    ---
    Dependency injection and inversion of control.

</div>

## Where to start

- [Closures and `setTimeout`](javascript/setTimeout-and-closures.md): why a loop that starts five timers prints the same number five times.
- [Promise APIs](javascript/promise-apis-all-allsettled-race-any.md): when to use `all`, `allSettled`, `race` or `any`.
- [Libuv and the event loop](nodejs/libuv-and-event-loop.md): which callback Node.js runs first.
- [useMemo](react/useMemo.md): how to stop React repeating a slow calculation on every render.
- [Dependency injection](php/dependency-injection.md): why a class shouldn't create the services it needs.
