---
title: "JavaScript execution contexts"
description: "Follow a variable and a function through the two stages of script execution."
---

# JavaScript execution contexts { #execution-context-in-javascript }

Why does the first line print `undefined` even though the script assigns a number to `total`? Predict both lines, then run the example.

<div class="playground" markdown>

```js title="Execution order"
console.log(total);
var total = 5;
function double(value) {
  return value * 2;
}
console.log(double(total));
```

</div>

??? success "Reveal the output"
    The first line prints `undefined`. The final line prints `10`.

## Follow the execution

An execution context tracks running code and the bindings it can access. For a classic script, picture two stages.

| Stage | What happens to `total` | What happens to `double` |
| --- | --- | --- |
| Set up | The `var` binding starts as `undefined`. | The function is available. |
| Execute | The first log reads the initial value, then the assignment stores `5`. | The call creates a new context with `value` set to `5`. |

The function returns `10`. Its context leaves the [call stack](javascript-call-stack.md) and the script resumes. Try moving the last line above the assignment. What does multiplying `undefined` by two produce?

!!! note "A different rule for let and const"
    Replace `var` with `let` and the first read throws a `ReferenceError`. See the [temporal dead zone](temporal-dead-zone.md).

## Where asynchronous work fits

A running JavaScript job executes synchronously. A browser can handle a timer while that job runs. The [event loop](async-js-and-event-loop.md) lets the callback run later.

## Check your understanding

When does the assignment in `var total = 5` run?

??? success "Show answer"
    The binding starts as `undefined`. It gets the value `5` when execution reaches the assignment.

## Continue learning

- Next lesson · [The JavaScript call stack](javascript-call-stack.md)
- All lessons · [JavaScript learning path](index.md)
