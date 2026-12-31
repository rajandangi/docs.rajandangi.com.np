---
title: "Debouncing and throttling"
description: "Control how often search and scroll handlers run during bursts of events."
---

# Debouncing and throttling

*Background · [JavaScript closures](closures.md)*

Should a search run on every keystroke? Try both strategies side by side. Save the four JavaScript blocks below as the named files in the same folder as this HTML, then open the page and watch the console.

```html title="index.html"
<label>Debounced search <input id="search"></label>
<label>Throttled search <input id="search2"></label>
<script src="debounce.js"></script>
<script src="debounce-example.js"></script>
<script src="throttle.js"></script>
<script src="throttle-example.js"></script>
```

## Debouncing

Debouncing delays the execution of a function until after a specified time has passed since it was last invoked. It's like saying, "Wait until the user stops typing before making the API call."

### How It Works

```javascript linenums="1" title="debounce.js"
const debounce = (fn, delay) => {
    let timer;
    return function() {
        const context = this;
        const args = arguments;

        clearTimeout(timer);

        timer = setTimeout(() => {
            fn.apply(context, args);
        }, delay);
    }
}
```

### Real-World Example

```javascript linenums="1" title="debounce-example.js"
// Function we want to debounce
const getData = (searchTerm) => {
    console.log('Fetching:', searchTerm);
    // API call would go here
}

// Create debounced version
const debouncedGetData = debounce(getData, 300);

// Use it with an input field
document.getElementById('search').addEventListener('input', function(e) {
    debouncedGetData(e.target.value);
});
```

In this example, the API call is only made 300ms after the user stops typing.

## Throttling

Throttling limits how often a function can be called in a given time period. It's like saying, "No matter how many times this event fires, only execute the function once every X milliseconds."

### How It Works

```javascript linenums="1" title="throttle.js"
const throttle = (fn, limit) => {
    let flag = true;
    return function() {
        const context = this;
        const args = arguments;

        if (flag) {
            fn.apply(context, args);
            flag = false;

            setTimeout(() => {
                flag = true;
            }, limit);
        }
    }
}
```

### Real-World Example

```javascript linenums="1" title="throttle-example.js"
// Create throttled version of getData
const throttledGetData = throttle(getData, 400);

// Use it with an input field
document.getElementById('search2').addEventListener('input', function(e) {
    throttledGetData(e.target.value);
});
```

With throttling, the function executes immediately, then waits for the specified time before it can execute again.

## :thinking: When to Use Which?

- **Use debouncing** when you want to wait for a pause in activity before taking action (search inputs, window resizing)
- **Use throttling** to limit how often you respond to repeated events such as scrolling or dragging

## :bulb: Key Differences

| Debouncing | Throttling |
|------------|------------|
| Delays function execution until after a period of inactivity | Limits execution to at most once per interval |
| Ideal for search inputs, form validation | Ideal for scroll events, mousemove, game input |
| Function might never execute if events keep firing | The first event runs immediately. Events during the cooldown are skipped |

Both techniques are essential tools for frontend developers to create responsive and performant user interfaces.

## Check your understanding

Which strategy waits until typing pauses?

??? success "Show answer"
    A trailing debounce restarts the timer on each input and uses the latest value.

## Continue learning

- Next lesson · [Event delegation and propagation](event-delegation.md)
- Related · [Closures and setTimeout in loops](timers-and-closures.md)
