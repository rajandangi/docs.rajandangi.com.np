---
title: "Dynamic typing in JavaScript"
description: "Reassign a variable across data types and inspect how its value changes."
---

# Dynamic typing in JavaScript { #javascript-loosely-typed-language }

*Background · [Undefined values and undeclared names](undefined-vs-not-defined.md)*

JavaScript is dynamically typed. Values have types, and a mutable binding can refer to values of different types over time. Type coercion is a separate behavior. For example, `"5" + 1` produces `"51"`.

In statically typed languages (like C or C++), you must declare the type of a variable, and it can only store values of that type:

```c
// C language example
int a;
a = 10;        // ✔ Valid
a = "Hello";   // ✖ Error: Cannot assign string to int
```

In **JavaScript**, variables are flexible:

```javascript
var a;
a = 10;           // a is now a number
a = "Hello";      // a is now a string
a = true;         // a is now a boolean
```

You can reassign different types of values to the same variable without any errors!

---

## :octicons-light-bulb-16: Example: Changing Types in JavaScript

Here's a step-by-step example:

```javascript
var a;
console.log("Step 1, a =", a); // undefined

a = 10;
console.log("Step 2, a =", a); // number

a = "Hello World";
console.log("Step 3, a =", a); // string
```

```console title="Console Output"
Step 1, a =  undefined
Step 2, a =  10
Step 3, a =  Hello World
```

---


!!! abstract "Key Takeaway"
    - **Dynamically typed** means you don't need to declare variable types.
    - Variables can change their type at runtime.
    - This provides flexibility, but you need to be careful to avoid type-related bugs

## Check your understanding

After `let cost = 5` and `cost = "5"`, what does `typeof cost` return?

??? success "Show answer"
    It returns `"string"`. The quotes make the new value a string.

## Continue learning

- Next lesson · [Lexical scope and the scope chain](scope-chain-scope-lexical-environment.md)
- Related · [Map, filter and reduce](map-filter-reduce.md)
