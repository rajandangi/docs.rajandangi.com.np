---
title: "JavaScript closures"
description: "Trace a returned function in the debugger and see which outer variables it can still read."
---

# JavaScript closures { #closures-in-javascript }

What can an inner function still read after its parent returns? Review the [scope chain](scope-chain-scope-lexical-environment.md) if you are new to variable lookup.

Consider this simple example:

```javascript linenums="1" title="index.js"
function x() {
    var a = 7; // 'a' is lexically scoped to function x
    function y() {
        // 'y' is lexically inside 'x'
        console.log(a); // Tries to find 'a' in y's scope, then looks up to x's scope
    }
    y();
}
x();
```

When `y()` is executed, it needs the value of `a`. JavaScript's lexical scoping rule means `y()` first looks in its own local scope. Not finding `a` there, it looks up to its lexical parent's scope, which is `x()`. It finds `a` in `x()`'s scope and uses its value.

```console title="Expected Output"
7
```

This seems straightforward. But what happens when we return the inner function *before* executing it?

## ✨ The Magic of Returning Functions

Let's modify the previous example:

```javascript linenums="1" title="index.js"
function x() {
    var a = 7;
    function y() {
        console.log(a);
    }
    return y; // Return the function y itself, not its result
}

var z = x(); // Execute x(), which returns function y. Store y in z.
console.log(z);

// What happens now when we call z()?
z();
```

**Here's the puzzle:**

1.  We execute `x()`, and it returns the *entire function* `y`. This returned function is stored in the variable `z`.
2.  After line 9 (`var z = x();`), the function `x()` has finished executing. Its execution context is gone from the call stack. Normally, we'd expect its local variable `a` to be garbage collected.
3.  But then, on line 13 (`z();`), we execute the function that *used to be* `y`. This function still needs to access variable `a`. How does it find it if `x()` is gone?

```console title="Expected Output"
ƒ y() {
    console.log(a);
}
7
```

It still prints `7`!

!!!tip "This happens because of **closures**."

## 🤔 What is a Closure?

{==

A closure is the combination of a function bundled together with references to its surrounding state (the **lexical environment**). In simpler terms, **a closure gives you access to an outer function’s scope from an inner function, even after the outer function has finished executing.**

==}

When `y` was returned from `x`, it didn't just return the function's code; it returned the function *along with* a persistent reference to its lexical environment, which included the variable `a`. This "package" of the function and its environment is the closure.

Picture the closure as a backpack. `y` packs the variables it needs before it leaves home:

=== "x() runs"

    --8<-- "includes/closures/step-1.svg"

    Line 9 calls `x()`. Its context holds `a` and the function `y`.

=== "x() leaves"

    --8<-- "includes/closures/step-2.svg"

    `x()` returns `y` and leaves the stack. `z` now holds `y`, and `y` still has its backpack with `a` inside.

=== "z() runs"

    --8<-- "includes/closures/step-3.svg"

    Line 13 calls `z()`, which is `y`. It has no `a` of its own, so it opens the backpack and prints `7`.

??? example "See it in the browser debugger"

    This is the first example, paused inside `y()`. `a` is listed under **Closure (x)**, not under Local.

    ![Chrome DevTools paused inside y. The Scope panel lists Closure (x) with a: 7.](./assets/closures/debugger-closure.webp){ loading=lazy width=1600 height=941 }

## :safety_pin: Closures Capture References, Not Just Values

Closures don't just capture the *value* of a variable at the moment the closure is created; they capture a *reference* to the variable itself. This means if the variable's value changes *before* the closure is executed, the closure will see the updated value.

Consider this:

```javascript linenums="1" title="index.js"
function x() {
    var a = 7;
    function y() {
        console.log(a); // 'a' here refers to the variable 'a' in x's scope
    }
    a = 100; // Change 'a' *after* y is defined, but *before* y is returned/called
    return y;
}

var z = x();
console.log(z);
z(); // Execute the closure
```

!!! question "What will `z()` print now?"

```console title="Expected Output"
ƒ y() {
    console.log(a);
}
100
```

It prints `100` because the closure associated with `y` holds a reference to the *variable* `a`. By the time `z()` (which is `y`) is executed, the value of `a` in its remembered lexical scope is `100`. The variable `a` wasn't garbage collected because the closure still held a reference to it.

--8<-- "includes/closures/live-value.svg"

??? example "See it in the browser debugger"

    In this run `a` starts at `10` instead of `7`. By the time `z()` runs, the closure still holds the latest value, `100`.

    ![Chrome DevTools paused inside y. The Scope panel lists Closure (x) with a: 100.](./assets/closures/debugger-updated-value.webp){ loading=lazy width=1600 height=987 }

## :material-key-chain: Nested Functions and Chained Closures

Closures work across multiple levels of nested functions. An inner function forms closures over the scope of all its parent functions.

```javascript linenums="1" title="index.js"
function grandParent() {
  var c = 900;
  function parent() {
    var b = 20;
    function child() {
      var a = 10;
      console.log(a, b, c); // Accesses variables from all parent scopes
    }
    child();
  }
  parent();
}

grandParent();
```

When `child()` executes, it needs `a`, `b`, and `c`.

*   It finds `a` in its own scope.
*   It finds `b` in its lexical parent's scope (`parent`).
*   It finds `c` in its grandparent's scope (`grandParent`).

If `child` were returned, its closure would hold `b` and `c`. `a` is its own local variable, so `child` makes a new one on each call.

```console title="Expected Output"
10 20 900
```

--8<-- "includes/closures/nested.svg"

??? example "See it in the browser debugger"

    Paused inside `child()`. `a` is Local, and each parent has a closure of its own.

    ![Chrome DevTools paused inside child. The Scope panel lists Local with a: 10, Closure (parent) with b: 20 and Closure (grandParent) with c: 900.](./assets/closures/debugger-nested.webp){ loading=lazy width=1600 height=968 }


## :white_check_mark: Why Use Closures? (Use Cases)

Closures are fundamental to many patterns and techniques in JavaScript:

*   **Data Hiding and Encapsulation:** Creating private variables and methods (Module Pattern).
*   **Maintaining State in Asynchronous Operations:** Callbacks in `setTimeout`, event listeners, or promises often rely on closures to access variables from their original context.
*   **Function Factories:** Creating functions with preset configurations (e.g., currying).
*   **Memoization:** Caching results of expensive function calls.
*   **Iterators:** Implementing custom iteration logic.
*   **Partial Application & Currying:** Creating specialized functions from more general ones.

## :warning: Potential Downsides

While powerful, closures should be used mindfully:

*   **Memory Consumption:** Since variables within a closure's scope are not garbage collected as long as the closure exists, they can potentially consume significant memory if closures are created excessively or hold large data structures unnecessarily.
*   **Memory Leaks:** If closures are inadvertently kept alive (e.g., circular references, uncleared event listeners), the memory they hold onto will never be released, leading to memory leaks.

Understanding closures is key to mastering JavaScript, enabling you to write more elegant, efficient, and powerful code.

## Predict the output

Call the counter twice, then try creating a second counter.

<div class="playground" markdown>

```js title="Independent counters"
function counter() {
  let count = 0;
  return () => ++count;
}
const next = counter();
console.log(next());
console.log(next());
```

</div>

??? success "Reveal the output"
    The calls print `1` and `2`. Both read and update the same binding.

## Check your understanding

What happens if two counters come from separate calls to the same factory?

??? success "Show answer"
    Each call creates its own binding. Incrementing one counter leaves the other unchanged.

## Continue learning

- Next lesson · [Closures and setTimeout in loops](timers-and-closures.md)
- Review · [Block scope and shadowing](block-scope-function-scope-shadowing.md)
