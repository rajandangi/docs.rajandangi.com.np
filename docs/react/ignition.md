---
title: "Setting up React with Parcel"
description: "Use npm, a package manifest and Parcel to run a local React project."
---

# Setting up React with Parcel { #02-igniting-our-app }

*02 - Igniting our app*

## Set up a project

Use Node.js 22 or 24 with npm. In a new project directory run these commands.

```bash
npm init -y
npm pkg delete main
npm install react@19 react-dom@19
npm install -D parcel@2
```

```html title="index.html"
<!doctype html>
<html lang="en">
  <head><meta charset="utf-8"><title>React with Parcel</title></head>
  <body>
    <div id="root"></div>
    <script type="module" src="./app.jsx"></script>
  </body>
</html>
```

```jsx title="app.jsx"
import { createRoot } from "react-dom/client";

function App() {
  return <h1>Hello from React</h1>;
}

createRoot(document.getElementById("root")).render(<App />);
```

Run `npx parcel index.html` and open the local URL printed by Parcel. Look for the heading “Hello from React”.

| Tool | Role |
| --- | --- |
| npm | Installs dependencies locally by default and records versions in the project. |
| npx | Runs a package executable, using a local copy when available. It can download missing packages. |
| Parcel | Bundles application modules and assets into files for the browser. |

## Types of Dependencies

There are two types of dependencies in the packages we install:

1. **Dev dependencies**: These are the packages required only during the development phase. They are not needed in the production environment. Examples include testing frameworks, build tools, and transpilers. In `package.json`, they are listed under the `devDependencies` section.

2. **Normal dependencies**: These are the packages required for the application to run in both development and production environments. They are essential for the application to function correctly. In `package.json`, they are listed under the `dependencies` section.

## Caret (^) and Tilde (~) in `package.json`

--8<-- "includes/react/semver.svg"

| In `package.json` | Versions npm can install |
|:------------------|:-------------------------|
| `^3.9.2`          | 3.9.2 and later, below 4.0.0 |
| `~3.9.2`          | 3.9.2 and later, below 3.10.0 |
| `3.9.2`           | 3.9.2 only |

| Command | What it does |
|:--------|:-------------|
| `npm install <lib> --save-exact` | Saves the exact version, with no caret or tilde |
| `npm config set save-exact true` | Makes saving the exact version the default |
| `npm config set save-prefix '~'` | Makes the tilde the default, not the caret |
| `npm update` | Updates to the latest versions the ranges allow |
| `npm outdated` | Lists packages that have newer versions |
| `npm install <lib>@latest` | Installs the latest version, which may have breaking changes |


## What is the role of the *package-lock.json* file?

- The package-lock.json file in npm serves as a lockfile that captures the exact versions of packages and their dependencies.
- It ensures that the same version of packages is used across different installations or environments.
- This consistency prevents unexpected package versions and helps avoid compatibility issues.
- When you install or update packages using npm, it checks the `package-lock.json` file to ensure the specified versions are installed.
- This lockfile is especially important when collaborating on projects as it guarantees that all contributors use consistent package versions.

## Transitive Dependencies

- When a dependency has its own dependencies, and those dependencies have their own dependencies, it is known as transitive dependencies.
- In a React project, inside the node_modules folder, every dependency folder has its own `package.json` file which contains the dependencies and the description of that dependency.

## Why should we not push the *node_modules* to git or production?

- Node_modules are huge in size.
- If we have `package.json` and `package-lock.json`, we can recreate the `node_modules` anytime.
- This is why it is not recommended to push the `node_modules`.

## Build Our App Using Parcel

To build our app using Parcel, run the following command:

```bash
npx parcel index.html
```

- Parcel is a web application bundler known for its developer-friendly experience.
- When you run `npx parcel index.html`, Parcel performs the following actions:

  - **Development mode (default)**
    - It starts a development server.
    - It serves the `index.html` file and watches for changes in your files.
    - It automatically reloads the browser when it detects changes.

  - **Build mode (with additional options)**
    - If you specify a build option (e.g., `npx parcel build index.html`), Parcel will create an optimized, production-ready bundle.
    - It minifies the code and optimizes assets for better performance.

## Loading modules

The [first lesson](inception.md) uses React 18 CDN scripts. In this project Parcel resolves imports from installed packages. Use `type="module"` on the entry script and import each API you need.

## HMR (Hot Module Replacement)

- **Functionality**: HMR exchanges, adds, or removes modules while an application is running without a full reload.
- **Development Speed**: This speeds up development by:
  - Retaining the application state, which is lost during a full reload.
  - Saving development time by only updating what has changed.
  - Instantly updating the browser when modifications are made to CSS/JS files, similar to changing styles directly in the browser's dev tools.
- **How It Works**:
  1. The application asks the HMR runtime to check for updates.
  2. The runtime asynchronously downloads the updates and notifies the application.
  3. The application asks the runtime to apply the updates.
  4. The runtime synchronously applies the updates.

## How Does Parcel Know There Are Changes in the File/Code?

- **File Watching Algorithm**: Parcel uses a file-watching algorithm developed in C++.
- **Tracking Changes**: This algorithm keeps track of every file and every change made to a file.

## How Does Parcel Perform Builds So Quickly?

- **Caching**: When the server is started using Parcel for the first time, it creates a folder named `.parcel-cache` in the project.
- **Cache Updates**: Parcel uses caching and updates the cache after every subsequent build.


## What Other Things Does [Parcel](https://parceljs.org) Do?

- **Zero Configuration**: Automatically detects the entry point and handles configuration.
- **Code Splitting**: Supports dynamic imports for optimized loading.
- **Asset Management**: Inlines small assets and handles URL references.
- **Development Server**: Includes a built-in server with live reloading and HMR.
- **Tree Shaking**: Removes unused code to reduce bundle size.
- **Source Maps**: Generates source maps for easier debugging.
- **Environment Variables**: Supports configuration for different environments.
- **Minification**: Automatically minifies CSS and JS in production.
- **TypeScript Support**: Built-in support for TypeScript.
- **Plugin System**: Allows custom plugins for extended functionality.
- **Modern JavaScript**: Integrates with Babel for latest ECMAScript features.
- **PWA Support**: Generates service workers and manifest files.
- **Multi-Target Builds**: Supports building for browsers, Node.js, and Electron.
- **Dependency Management**: Automatically resolves and installs dependencies.

## Removing "main" from package.json

- The `main` field in `package.json` specifies the entry point (e.g., `App.js`)
- Since Parcel handles the entry point through commands, the `main` field is not needed
- Having `main` can cause errors when running `npx parcel build index.html`
- Solution: Simply delete the `main` field from `package.json`

## Making Our App Compatible with Older/Specific Browsers

- To make the app compatible with older/specific browsers, use `browserslist`.
- Add `browserslist` configuration in `package.json`
- Example:
```json
{
"browserslist": [
    "last 2 versions",
    "> 1%"
]
}
```
- Parcel uses `browserslist` from `node_modules` to ensure compatibility.
- **Reference**: Refer to [browserslist.dev](https://browserslist.dev)

## Check your understanding

Why install Parcel as a development dependency?

??? success "Show answer"
    It builds the app during development and packaging. The browser loads the resulting files.

## Continue learning

- Next lesson · [JSX and function components](laying-the-foundation.md)
- Related · [CommonJS and ES modules](../nodejs/commonjs-and-es-modules.md)
