---
title: "Undefined values and undeclared names"
description: "Distinguish an unassigned variable from a name that produces a ReferenceError."
---

# Undefined values and undeclared names { #undefined-vs-not-defined-in-javascript }

*Background · [Hoisting in JavaScript](hoisting.md)*

JavaScript handles variables in a unique way compared to many other programming languages, especially regarding the concepts of `undefined` and `not defined`.

## :grey_question: What is `undefined`?

`undefined` is a primitive value. An unassigned `var` binding holds it from the start of its scope. A `let` binding without an initializer gets it when its declaration runs. Reading a `let` or `const` binding earlier throws a `ReferenceError`.

```javascript title="Example: Hoisting and undefined"
console.log("a =", a); // Output: a = undefined
var a = 10;
console.log("a =", a); // Output: a = 10
```

!!! tip "Explanation"
    - `a` is declared with `var`. Before the value `10` is assigned, `a` exists in memory with the value `undefined`.
    - After the assignment, `a` holds the value `10`.


---

## :warning: What is `not defined`?

A variable is `not defined` when you try to access a variable that has never been declared in your code.

```javascript title=" Example: not defined "
console.log(x); // ReferenceError: x is not defined
```

!!! tip "Explanation"
    `x` has not been declared anywhere in the code. Trying to access it causes a `ReferenceError`.
---

## :vs: Key Differences

|               | `undefined`                     | `not defined`                                     |
|---------------|---------------------------------|---------------------------------------------------|
| **When?**     | Variable declared but unassigned | Variable never declared                           |
| **Error?**    | No error; value is `undefined`   | ReferenceError when accessed                      |
| **Example**   | `var a; console.log(a); // undefined` | `console.log(x); // ReferenceError: x is not defined` |

---

## Test for a missing value

`typeof missingName` returns `"undefined"` for an undeclared name. It also returns `"undefined"` for a declared variable whose value is `undefined`. Check where the binding is declared. A binding in the [temporal dead zone](temporal-dead-zone.md) still throws, even with `typeof`.

## Check your understanding

What happens when you read `let item` after its declaration without an initializer?

??? success "Show answer"
    The value is `undefined`. Reading the same binding before its declaration throws a `ReferenceError`.

## Continue learning

- Next lesson · [Dynamic typing in JavaScript](loosely-typed-language.md)
- Related · [Let, const and the temporal dead zone](temporal-dead-zone.md)
