---
title: JavaScript learning path
description: "Run small programs in your browser console. Start with a function call, then follow its variables through a closure and a timer."
icon: material/language-javascript
---

# JavaScript

Run small programs in your browser console. Start with a function call, then follow its variables through a closure and a timer.

You can start with a browser and a few lines of JavaScript. Run each example on a fresh page so earlier declarations do not interfere.

[Start the first lesson](how-javascript-works.md){ .md-button .md-button--primary }

## Execution and values

- **[JavaScript execution contexts](how-javascript-works.md)**<br>
    Follow a variable and a function through the two stages of script execution.
- **[The JavaScript call stack](javascript-call-stack.md)**<br>
    Trace nested calls and see how JavaScript returns to a paused function.
- **[Hoisting in JavaScript](hoisting.md)**<br>
    Compare function declarations, expressions and variables before their declarations run.
- **[Function calls and local variables](function-invocation-and-variable-environment.md)**<br>
    Step through two functions that use the same variable name and keep separate values.
- **[How JavaScript sets this](this-keyword.md)**<br>
    Inspect the global object and compare the value of this in different calling contexts.
- **[Undefined values and undeclared names](undefined-vs-not-defined.md)**<br>
    Distinguish an unassigned variable from a name that produces a ReferenceError.
- **[Dynamic typing in JavaScript](loosely-typed-language.md)**<br>
    Reassign a variable across data types and inspect how its value changes.

## Scope and closures

- **[Lexical scope and the scope chain](scope-chain-scope-lexical-environment.md)**<br>
    Follow JavaScript as it looks up a name across nested functions.
- **[Let, const and the temporal dead zone](temporal-dead-zone.md)**<br>
    See why reading a block binding too soon throws a ReferenceError.
- **[Block scope and shadowing](block-scope-function-scope-shadowing.md)**<br>
    Compare var, let and const when a block introduces a name that already exists.
- **[JavaScript closures](closures.md)**<br>
    Trace a returned function in the debugger and see which outer variables it can still read.
- **[Closures and setTimeout in loops](timers-and-closures.md)**<br>
    Predict why five timers print the same number and fix the loop with let or a function.
- **[Closure interview questions](closure-interview-questions.md)**<br>
    Practice explaining nested functions, captured parameters and garbage collection.

## Functions and arrays

- **[First-class functions](first-class-functions.md)**<br>
    Pass functions as arguments, return them from other functions and distinguish parameters from arguments.
- **[Callback functions](callback-functions.md)**<br>
    Compare immediate calls, callbacks and wrappers when attaching event listeners.
- **[Higher-order functions](higher-order-functions.md)**<br>
    Extract repeated logic by passing the calculation into a reusable function.
- **[Map, filter and reduce](map-filter-reduce.md)**<br>
    Transform arrays, select items and accumulate totals with examples using user records.
- **[Call, apply and bind](call-apply-bind.md)**<br>
    Choose how to supply a receiver and arguments when calling or saving a function.
- **[Implementing a simplified bind](bind-polyfill.md)**<br>
    Build a teaching version of bind that combines preset arguments with later ones.
- **[Function currying](function-currying.md)**<br>
    Turn a multi-argument function into a sequence of calls and reuse a partially applied calculation.

## Asynchronous JavaScript

- **[The browser event loop](async-js-and-event-loop.md)**<br>
    Trace browser timers, events and promise reactions through tasks and microtasks.
- **[JavaScript engines and runtimes](js-engine-architecture.md)**<br>
    Follow parsing, compilation, execution and garbage collection inside a JavaScript runtime.
- **[Nested callbacks and error handling](callback-hell.md)**<br>
    Recognize deeply nested callbacks and follow a sequence of dependent operations.
- **[Promises in JavaScript](promises.md)**<br>
    Inspect pending, fulfilled and rejected promises and build a chain of asynchronous operations.
- **[Async and await in JavaScript](promises-async-await.md)**<br>
    Compare promise chains with async functions and handle failed HTTP responses.
- **[Promise.all, allSettled, race and any](promise-apis-all-allsettled-race-any.md)**<br>
    Choose a promise combinator by comparing completion times, failures and result order.

## Browser events

- **[Debouncing and throttling](debouncing-throttling.md)**<br>
    Control how often search and scroll handlers run during bursts of events.
- **[Event delegation and propagation](event-delegation.md)**<br>
    Trace capture, target and bubbling phases and handle clicks with a parent listener.

## References
This documentation is highly inspired by the following resources:

:octicons-link-external-24: [ Namaste JavaScript - Season 1](https://www.youtube.com/watch?v=pN6jk0uUrD8&list=PLlasXeu85E9cQ32gLCvAvr9vNaUccPVNP)

:octicons-link-external-24: [ Namaste JavaScript - Season 2](https://youtu.be/78Homn79Qsk?list=PLlasXeu85E9eWOpw9jxHOQyGMRiBZ60aX)

Thanks to [Akshay Saini](https://www.youtube.com/@akshaymarch7) for creating these amazing videos and sharing his knowledge with the world. The documentation is designed to be beginner-friendly, so you can follow along even if you're new to programming.
