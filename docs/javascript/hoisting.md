---
title: "Hoisting in JavaScript"
description: "Compare function declarations, expressions and variables before their declarations run."
---

# Hoisting in JavaScript

*Background · [JavaScript execution contexts](how-javascript-works.md)*

Hoisting is a JavaScript behavior where variable and function declarations are moved to the top of their scope during the compilation phase. This means you can reference variables and functions before they are defined in the code.

## Example: Hoisting with `var` and Functions

```javascript linenums="1" title="index.js"
var x = 8;

function getName() {
    console.log("Hello World");
}

getName();
console.log(x);
```

```console title="Console Output"
Hello World                    index.js:4
8                               index.js:8
```

We can also try accessing them before their declarations:

```javascript linenums="1" title="index.js"
console.log(x);
getName();

var x = 8;

function getName() {
    console.log("Hello World");
}
```

```console title="Console Output"
undefined                       index.js:1
Hello World                    index.js:7
```

- `getName` is accessible and works as expected.
- `x` is `undefined` because only the declaration is hoisted, not the initialization.

If you remove `var x = 8;`

```javascript linenums="1" title="index.js"
console.log(x);
getName();

function getName() {
    console.log("Hello World");
}
```

```console title="Console Output"
Uncaught ReferenceError: x is not defined    index.js:1
```

- Now, `x` is not declared at all, so we get a ReferenceError.
- The error stops the program at line 1, so `getName()` on line 2 never runs.

??? question "Are `undefined` and `not defined` the same?"
    No, `undefined` means that the variable is declared but not initialised. `not defined` means the variable was never declared.

## 🔍 Inspecting Function Hoisting

```javascript linenums="1" title="index.js"
function getName() {
    console.log("Hello World");
}
console.log(getName)
```

```console title="Console Output"
ƒ getName() {
    console.log("Hello World");
}
```
It Just prints the function. :thinking:

:question: What if try to get function name before initialising it like did for `x` which gives `undefined`?

```javascript linenums="1" title="index.js"
console.log(getName)
var x = 8;
function getName() {
    console.log("Hello World");
}
```

```console title="Console Output"
ƒ getName() {
    console.log("Hello World");
}
```

!!! tip "Why Does This Happen?"
    Before JavaScript executes your code, it allocates memory for variables and functions. Functions are fully hoisted (their code is available), while variables declared with `var` are hoisted but initialized as `undefined`.

So,

```javascript linenums="1" title="index.js"
getName();
console.log(x);
console.log(getName);

var x = 8;
function getName() {
    console.log("Hello World");
}
```

```console title="Console Output"
Hello World                             index.js:7
undefined                               index.js:2
ƒ getName() {                           index.js:3
    console.log("Hello World");
}
```

:brain: So, let's dig down and see why it behaves like this. Remember how the execution context works from the previous sections.

JavaScript allocates memory to every variable and function before it runs the first line. Click through the steps and watch the memory in the card.

=== "Before line 1"

    --8<-- "includes/hoisting/step-1.svg"

    No line has run yet, but the memory is already there. `x` is `undefined`, and `getName` holds its whole function.

=== "getName()"

    --8<-- "includes/hoisting/step-2.svg"

    Line 1 calls `getName()`. The function is already in memory, so the call works and prints `Hello World`.

=== "Log x"

    --8<-- "includes/hoisting/step-3.svg"

    Line 2 finds `x` in memory, but nothing has given it a value yet. It prints `undefined`.

=== "Log getName"

    --8<-- "includes/hoisting/step-4.svg"

    Line 3 has no brackets after `getName`, so it prints the function instead of calling it.

=== "x = 8"

    --8<-- "includes/hoisting/step-5.svg"

    Line 5 gives `x` its value at last. A `console.log(x)` after this line would print `8`.

??? example "See it in the browser debugger"

    Put a breakpoint on the first line that runs. That line hasn't run yet, but the Scope panel already lists `getName` with its function, and `x` as `undefined`.

    ![Two views of Chrome DevTools paused on getName(). The Scope panel lists getName as a function and x as undefined.](./assets/hoisting/debugger-memory.webp){ loading=lazy width=1600 height=798 }

## :warning: `undefined` vs `not defined`

- A `var` binding starts as `undefined`. Reading a `let` or `const` binding before initialization throws a `ReferenceError`.
- If a variable is never declared, it is not defined and accessing it throws a ReferenceError.

## :bow_and_arrow: Hoisting with Arrow Functions
Arrow functions behave differently:

```javascript linenums="1" title="index.js"
getName();
console.log(x);

console.log(getName);

var x = 8;

var getName = () => {
    console.log("Hello World");
}
```

```console title="Console Output"
Uncaught TypeError: getName is not a function    index.js:1
```

!!! note "Why?"
    Arrow functions are not hoisted in the same way as regular functions. This one is stored in a `var`, so it is hoisted like any other `var`: `getName` is `undefined` until line 8 runs. You can't call `undefined`, so line 1 throws a TypeError.

Here is what each kind of function holds before line 1 runs:

--8<-- "includes/hoisting/who-is-ready.svg"

??? example "See it in the browser debugger"

    The breakpoint is on line 1. `getName` is an arrow function, `getName2` is a function expression, and `getName3` is a function declaration. Only `getName3` is ready.

    ![Chrome DevTools paused on line 1. The Scope panel lists getName and getName2 as undefined and getName3 as a function.](./assets/hoisting/debugger-arrow-function.webp){ loading=lazy width=1800 height=763 }

!!! quote "Points to Remember"
    Only function declarations are fully hoisted. Function expressions and arrow functions are treated as variables.


---

For more details, check out [this article on hoisting.](https://medium.com/swlh/hoisting-in-javascript-10729798a326)

## Check your understanding

Can you call a function assigned to `var run` before the assignment?

??? success "Show answer"
    No. At that point `run` is `undefined`, so calling it throws a `TypeError`.

## Continue learning

- Next lesson · [Function calls and local variables](function-invocation-and-variable-environment.md)
- Related · [Let, const and the temporal dead zone](temporal-dead-zone.md)
