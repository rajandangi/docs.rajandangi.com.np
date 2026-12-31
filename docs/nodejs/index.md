---
title: Node.js learning path
description: "Run JavaScript outside the browser, inspect the event loop and serve your first HTTP response."
icon: simple/nodedotjs
---

# Node.js

Run JavaScript outside the browser, inspect the event loop and serve your first HTTP response.

Install Node.js and check `node --version`. You will use a terminal and [JavaScript callbacks](../javascript/callback-functions.md).

[Start the first lesson](js-on-server.md){ .md-button .md-button--primary }

## Runtime and modules

- **[JavaScript on the server](js-on-server.md)**<br>
    Explore how Node.js combines V8 with file and networking APIs to serve clients.
- **[The Node.js REPL and globals](nodejs-repl.md)**<br>
    Try expressions in a terminal, reuse the last result and explore Node.js globals.
- **[CommonJS and ES modules](commonjs-and-es-modules.md)**<br>
    Export functions and share code with require, import and directory modules.
- **[How Node.js loads modules](diving-into-nodejs-repo.md)**<br>
    Inspect the CommonJS wrapper, local scope and the cache used by require.

## Asynchronous work and servers

- **[libuv and asynchronous I/O](libuv-and-async-io.md)**<br>
    Follow asynchronous work from JavaScript through libuv to the operating system.
- **[The Node.js event loop](libuv-and-event-loop.md)**<br>
    Compare nextTick, promises, timers and I/O in CommonJS and ES modules.
- **[The libuv thread pool](thread-pool-in-libuv.md)**<br>
    Distinguish worker-pool tasks from socket I/O and JavaScript worker threads.
- **[Creating an HTTP server with Node.js](creating-a-server.md)**<br>
    Listen on a local port and send different HTTP responses for different request paths.

## History of Node.js

- Node.js was created by Ryan Dahl in 2009.

- Ryan started with the [SpiderMonkey JavaScript engine](https://spidermonkey.dev), which was the first JavaScript engine to be used in a web browser. SpiderMonkey is Mozilla's JavaScript and WebAssembly Engine, used in Firefox, Servo and various other projects. It is written in C++, Rust and JavaScript. But, after just two days he switched to the [V8 JavaScript engine](https://v8.dev), which is the JavaScript engine used by Google Chrome, and never looked back.

- Initially, Ryan was working independently, but a company named Joyent was working on something similar to Node.js. They hired Ryan to work under them and funded his project, making a significant contribution to Node.js's development.

- The original name of Node.js was actually Web.js, but Ryan renamed it to Node.js because he intended it to be used for more than just web servers.

- Apache HTTP Server was a blocking server, so Ryan wanted to create a non-blocking server, which is why Node.js uses non-blocking I/O. The advantage of a non-blocking server is that it can handle multiple requests with fewer threads.

- In 2010, NPM (Node Package Manager) was introduced. NPM is a package manager for Node.js, and it played a critical role in the success of Node.js. Without NPM, Node.js might not have become as successful as it is today.

- Initially, Node.js was built only for macOS and Linux, but in 2011, it gained support for Microsoft Windows as well.

- In 2012, Isaac Z. Schlueter, the creator of NPM, began maintaining Node.js.

- In 2014, a developer named Fedor created a fork of Node.js called io.js, which led to controversy within the community. As a result, several developers began maintaining the io.js branch.

- In September 2015, Node.js and io.js were merged. The project kept the name Node.js, and a new Node.js Foundation looked after it.

- In 2019, the JS Foundation and the Node.js Foundation merged to form the OpenJS Foundation, which now maintains Node.js.

--8<-- "includes/node/history.svg"
