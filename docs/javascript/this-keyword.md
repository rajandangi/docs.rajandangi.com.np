---
title: "How JavaScript sets this"
description: "Inspect the global object and compare the value of this in different calling contexts."
---

# How JavaScript sets this { #the-this-keyword-in-javascript }

*Background · [Function calls and local variables](function-invocation-and-variable-environment.md)*

Understanding the `this` keyword is essential for mastering JavaScript, as its value changes depending on **how** and **where** it is used. Let's break down its behavior in different contexts.

---

## :globe_with_meridians: Global Context

Start with a classic browser script. At the top level of an ES module, `this` is `undefined`. In Node.js CommonJS files, top-level `this` starts as `module.exports`.

- The JavaScript engine creates a **Global Execution Context (GEC)**.
- The script runs in the page’s existing global environment.
- The `this` keyword is initialized to refer to this global object.

--8<-- "includes/this/empty-file.svg"

??? example "See it in the browser debugger"

    A breakpoint on the only line of an empty file. The Call Stack already lists `(anonymous)`, which is the global context.

    ![Chrome DevTools paused in an empty file. The Call Stack lists one entry, (anonymous).](./assets/this/debugger-empty-file.webp){ loading=lazy width=1800 height=679 }

Open the browser console and type:

```js
window; // [Window object]
this;   // [Window object]
window === this; // true
```

--8<-- "includes/this/same-object.svg"

### **Explanation:**
In the browser, the global object is named `window`. Functions and `var` variables declared in the global scope become properties of `window`. `let` and `const` variables do not. The `this` keyword, when used in the global scope, also refers to the `window` object.

??? example "See it in the browser console"

    Type `this` and the console answers with the `Window` object. Typing `window` gives the same list.

    ![Browser console where this has been typed. The answer is the Window object and its list of properties.](./assets/this/console-this.webp){ loading=lazy width=1600 height=1001 }

---

## :material-space-station: What Is the "Global Space"?

Any variable or function declared **outside** of any function or block resides in the **global space**. For example:

```javascript linenums="1" title="index.js"
var y = 10;
function z() {
    var x = 20;
}
console.log(window.y); // 10
console.log(y); // 10
console.log(this.y); // 10
console.log(x); // ReferenceError: x is not defined
```

--8<-- "includes/this/global-space.svg"

??? example "See it in the browser debugger"

    Paused on line 1. `y` and `z` are already in the Global list. `y` is `undefined` because line 1 has not run yet.

    ![Chrome DevTools paused on line 1. The Global scope lists y as undefined and z as a function.](./assets/this/debugger-global-space.webp){ loading=lazy width=1800 height=764 }

All the following refer to the **same value** in the global scope:

```javascript linenums="1" title="index.js"
window.y === y && y === this.y // true
```


!!! abstract "Summary: How Does `this` Work?"
    - **In the global scope** (browser): `this` refers to `window`.
    - **In Node.js**: at the top of a CommonJS file, `this` refers to `module.exports`. Inside a plain function it refers to the `global` object.
    - **Inside an object’s method**: `this` refers to the **object itself**.
    - **Inside a function (non-strict mode)**: `this` refers to the global object.
    - **Inside a function (strict mode)**: `this` is `undefined`.
    - **Arrow functions**: `this` is lexically scoped and inherits `this` from the parent scope.
    - **DOM event handlers**: `this` refers to the HTML element the handler is attached to.

---

## :simple-googlelens: Examples

To find `this`, look at how the function is called:

--8<-- "includes/this/who-is-this.svg"

### Global Scope

```javascript linenums="1"
// Uncommenting this line changes 'this' in functions to undefined
// "use strict";

console.log(this); // In browsers: window (global object)
```

### Inside a Function

```javascript linenums="1"
function myFunction() {
    console.log(this);
}

myFunction();         // non-strict mode: window | strict mode: undefined
window.myFunction();  // window
```

### Inside an Object Method

```javascript linenums="1"
const student = {
    name: 'Rajan',
    getName: function () {
        console.log(this);
    }
};
student.getName(); // {name: 'Rajan', getName: ƒ}
```

### Method Borrowing with call, apply, bind

```javascript linenums="1"
const student2 = { name: 'Bhawana' };

// Borrow getName method from student
student.getName.call(student2); // { name: 'Bhawana' }
```

### Inside an Arrow Function

!!! tip
    **Arrow functions do NOT have their own `this`; they inherit `this` from where they are defined.**

```javascript linenums="1"
const obj = {
    name: 'Rajan',
    getName: () => {
        console.log(this);
    }
};
obj.getName(); // window (module.exports in a Node.js CommonJS file)
```

#### Nested Arrow Functions

```javascript linenums="1"
const obj2 = {
    name: 'Rajan',
    getName: function () {
        const inner = () => {
            console.log(this);
        };
        inner();
    }
};
obj2.getName(); // {name: 'Rajan', getName: ƒ}
```
Here, the arrow function's `this` is inherited from its parent scope, which is the method where `this` refers to `obj2`.

---

### `this` in DOM Event Handlers

```javascript linenums="1"
const button = document.querySelector('button');
button.addEventListener('click', function () {
    console.log(this); // Refers to the <button> element
});
```


!!! quote "Quick Reference"
    - In a non-strict plain function call, `this` refers to the **global object** (`window` in browsers, `global` in Node.js).
    - Inside an object method, `this` refers to the **object**.
    - In arrow functions, `this` is inherited (lexical).
    - In DOM event handlers, `this` is the element on which the handler is placed.
    - In strict mode, `this` inside functions (not called as a method) is `undefined`.


!!! tip
    An empty JS file is the shortest possible JS program, since it still sets up the global context (`window`, `this`, etc.).

## Check your understanding

What is `this` at the top level of a browser ES module?

??? success "Show answer"
    It is `undefined`. A classic browser script uses the window proxy instead.

## Continue learning

- Next lesson · [Undefined values and undeclared names](undefined-vs-not-defined.md)
- Related · [Call, apply and bind](call-apply-bind.md)
