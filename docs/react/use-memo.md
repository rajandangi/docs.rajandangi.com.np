---
title: "React useMemo and expensive calculations"
description: "Measure when React repeats a calculation and cache the result while its input stays the same."
---

# React useMemo and expensive calculations { #usememo }

*Background · [React hooks and rendering](lets-get-hooked.md)*

Why does a theme switch recalculate a prime number? The button updates component state, so React calls the component again. You can see which parts run by watching the console.

## Set up the calculation

Use the [React project with Parcel](ignition.md). Save this helper next to `app.jsx`. It counts primes starting at 2. The upper bound keeps this deliberately simple exercise small.

```js title="prime.js"
export function findNthPrime(n) {
  if (!Number.isInteger(n) || n < 1 || n > 50000) return null;
  let count = 0;
  for (let candidate = 2; ; candidate++) {
    let prime = true;
    for (let factor = 2; factor * factor <= candidate; factor++) {
      if (candidate % factor === 0) {
        prime = false;
        break;
      }
    }
    if (prime && ++count === n) return candidate;
  }
}
```

## Watch the component render

Replace `app.jsx` with this file. Open the console, enter `6` and toggle the theme. You should see `13` on screen and a new calculation in the console.

```jsx title="app.jsx"
import { useMemo, useState } from "react";
import { createRoot } from "react-dom/client";
import { findNthPrime } from "./prime.js";

function App() {
  const [input, setInput] = useState("6");
  const [dark, setDark] = useState(false);
  const n = Number(input);

  console.count("Calculation");
  const prime = findNthPrime(n);

  return (
    <main style={{ background: dark ? "#202522" : "white", color: dark ? "white" : "black" }}>
      <button onClick={() => setDark(value => !value)}>Toggle theme</button>
      <label>Position
        <input type="number" min="1" max="50000" value={input}
          onChange={event => setInput(event.target.value)} />
      </label>
      <p>{prime ?? "Enter a whole number from 1 to 50000"}</p>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
```

--8<-- "includes/react/memo-without.svg"

## Cache a result with useMemo

Replace the two lines starting with `console.count` and `const prime` inside `App` with this block. Keep the hook at the top level, before the return.

```jsx
const prime = useMemo(() => {
  console.count("Calculation");
  return findNthPrime(n);
}, [n]);
```

--8<-- "includes/react/memo-with.svg"

| Action | Direct calculation | With `useMemo` |
| --- | --- | --- |
| First render | Runs | Runs |
| Toggle theme | Runs | Can reuse the result |
| Change 6 to 7 | Runs and returns 17 | Runs and returns 17 |

Try `50000` and compare theme changes in the browser profiler. Measure before adding a cache. Cheap calculations often need no optimization.

!!! note "Reading the console"
    Development Strict Mode can call the calculation twice. React can also discard the cached value. Keep the calculation pure and remove the diagnostic log when you finish.

## Further Reading

- [:octicons-link-external-16: React Docs: useMemo](https://react.dev/reference/react/useMemo)
- [:octicons-link-external-16: React Docs: useCallback](https://react.dev/reference/react/useCallback)

## Check your understanding

Should the theme be in the dependencies of the prime calculation?

??? success "Show answer"
    The calculation only reads the number. Changing the theme can reuse the previous result.

## Continue learning

- Related · [Custom hooks and lazy loading](optimizing-our-app.md)
- All lessons · [React learning path](index.md)
