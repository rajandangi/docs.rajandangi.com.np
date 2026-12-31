---
title: "Function calls and local variables"
description: "Step through two functions that use the same variable name and keep separate values."
---

# Function calls and local variables { #function-invocation-and-variable-environment-in-javascript }

*Background · [The JavaScript call stack](javascript-call-stack.md)*

This program has three variables, and all of them are called `x`. Why don't they get mixed up?

```javascript linenums="1" title="index.js"
var x = 1;
a();
b();
console.log(x);

function a(){
    var x= 10;
    console.log(x)
}

function b(){
    var x= 100;
    console.log(x)
}
```

??? question "Take a guess: what does it print?"

    ```console
    10                                  index.js:8
    100                                 index.js:13
    1                                   index.js:4
    ```

    The last line is the surprise. `a()` and `b()` both set an `x`, but the first `x` is still `1`.

Every function call gets its own **execution context**, with its own memory for variables. That memory is called the **variable environment**.

!!! abstract "Two phases and a stack"

    Every execution context has two phases:

    1.  **Creation phase:** JavaScript makes room for the variables and functions. A `var` starts as `undefined`. A function declaration is stored whole.
    2.  **Execution phase:** the code runs one line at a time.

    The **call stack** keeps track of the contexts. The **Global Execution Context (GEC)** goes in first. Each call puts a **Function Execution Context (FEC)** on top, and it comes off when the function finishes.

## 🥞 Step-by-Step Execution

Each card below is an execution context. Only the top card is awake. The one under it naps until the top one leaves.

Click through the steps and watch `x`.

=== "Set up"

    --8<-- "includes/function-invocation/step-01.svg"

    Nothing has run yet. JavaScript creates the GEC, puts it on the call stack, and makes room for `x`, `a` and `b`. `x` is `undefined`, but `a` and `b` already hold their whole functions. That's why line 2 can call `a()` before line 6 defines it.

=== "x = 1"

    --8<-- "includes/function-invocation/step-02.svg"

    Line 1 runs, and the global `x` changes from `undefined` to `1`.

=== "Call a()"

    --8<-- "includes/function-invocation/step-03.svg"

    Line 2 calls `a()`. A new context lands on top of the stack, and the GEC pauses at line 2. `a()` has an `x` of its own, and it starts as `undefined`.

=== "a() logs"

    --8<-- "includes/function-invocation/step-04.svg"

    Line 7 sets the local `x` to `10`. Line 8 looks for `x` in the current context, finds that one, and prints `10`. The global `x` is still `1`.

=== "a() leaves"

    --8<-- "includes/function-invocation/step-05.svg"

    `a()` has finished, so its context comes off the stack and takes its `x` with it. The GEC wakes up and carries on after line 2.

=== "Call b()"

    --8<-- "includes/function-invocation/step-06.svg"

    Line 3 calls `b()`, and the same thing happens again. `b()` gets a new context with a new `x`, which starts as `undefined`.

=== "b() logs"

    --8<-- "includes/function-invocation/step-07.svg"

    Line 12 sets this `x` to `100`, and line 13 prints `100`.

=== "b() leaves"

    --8<-- "includes/function-invocation/step-08.svg"

    `b()` has finished, and its context comes off the stack. The GEC wakes up again.

=== "Last log"

    --8<-- "includes/function-invocation/step-09.svg"

    Line 4 looks for `x` in the current context. That's the GEC now, so it finds the global `x` and prints `1`.

=== "Done"

    --8<-- "includes/function-invocation/step-10.svg"

    There's nothing left to run. The GEC comes off, the stack is empty, and the program ends. 🎉

## 🧠 What to Remember

- Each call gets its own context, so each call gets its own variables.
- JavaScript looks for a variable in the current context first.
- When a function finishes, its context leaves the stack.

> For video explanation, refer to [Namaste Javascript series](https://youtu.be/gSDncyuGw0s?list=PLlasXeu85E9cQ32gLCvAvr9vNaUccPVNP).

## Check your understanding

Two functions each declare a local `x`. Does assigning one change the other?

??? success "Show answer"
    Each call has its own binding. Assigning one leaves the other unchanged.

## Continue learning

- Next lesson · [How JavaScript sets this](this-keyword.md)
- Related · [Lexical scope and the scope chain](scope-chain-scope-lexical-environment.md)
