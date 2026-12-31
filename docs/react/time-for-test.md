---
title: "React testing with Jest and Testing Library"
description: "Run a component test with mock data and verify search and rating filters."
---

# React testing with Jest and Testing Library { #13-time-for-test }

*13 - Time for Test*

*Background · [Fetching data with useEffect](exploring-the-world.md)*

A restaurant search can look correct even when its filter does nothing. Try testing the feature with two restaurants, one right on the rating boundary.

## Choose a test

| Scope | What you exercise | Example |
| --- | --- | --- |
| Unit | A calculation or isolated component | Does a rating of 4 qualify? |
| Integration | Several pieces working together | Does clicking a filter change the visible list? |
| End to end | A running app in a browser | Can a visitor add a restaurant order to the cart? |

Run the flow manually first. Use automated tests for the behavior you want to check on every change.

## Set up a small project

Use a fresh folder with Node.js 22 or 24 and npm. This example uses React 19, Jest 30 and Testing Library 16. Jest runs the tests, jsdom provides a DOM, and Babel transforms JSX.

```bash
npm init -y
npm install react@19 react-dom@19
npm install -D jest@30 babel-jest@30 jest-environment-jsdom@30 @babel/core@7 @babel/preset-env@7 @babel/preset-react@7 @testing-library/react@16 @testing-library/dom@10 @testing-library/jest-dom@6
npm pkg set scripts.test="jest" scripts.watch-test="jest --watchAll"
```

Save each file below in that folder. Keep the Babel settings under `test` so they only apply during tests.

```json title="babel.config.json"
{
  "env": {
    "test": {
      "presets": [
        ["@babel/preset-env", { "targets": { "node": "current" } }],
        ["@babel/preset-react", { "runtime": "automatic" }]
      ]
    }
  }
}
```

```js title="jest.config.cjs"
module.exports = {
  testEnvironment: "jsdom",
  setupFilesAfterEnv: ["@testing-library/jest-dom"]
};
```

## Test a component in isolation

This card displays a name and rating supplied by its parent. The test finds the heading by its accessible name and checks the rating separately.

```jsx title="ItemCard.jsx"
export default function ItemCard({ name, rating }) {
  return <li><h2>{name}</h2><span>{rating} stars</span></li>;
}
```

```jsx title="ItemCard.test.jsx"
import { render, screen } from "@testing-library/react";
import ItemCard from "./ItemCard";

test("shows the restaurant and its rating", () => {
  render(<ul><ItemCard name="Burger King" rating={4.5} /></ul>);
  expect(screen.getByRole("heading", { name: "Burger King" })).toBeInTheDocument();
  expect(screen.getByText("4.5 stars")).toBeInTheDocument();
});
```

Run `npm test` here. You should see one passing test. The matcher `toBeInTheDocument` comes from the setup file in the Jest configuration.

## Test search and filtering together

Keep the fixture small enough to check by eye. Burger King should pass both filters. Momo House is exactly at the cutoff.

```json title="resListData.json"
[
  { "id": "1", "name": "Burger King", "rating": 4.5 },
  { "id": "2", "name": "Momo House", "rating": 4 }
]
```

The component accepts a request function. In the browser it defaults to `fetch`. The tests inject a mock so there is no need for an API server or global overrides.

```jsx title="Body.jsx"
import { useEffect, useState } from "react";
import ItemCard from "./ItemCard";

export default function Body({ request = fetch }) {
  const [items, setItems] = useState(null);
  const [failed, setFailed] = useState(false);
  const [query, setQuery] = useState("");
  const [topOnly, setTopOnly] = useState(false);

  useEffect(() => {
    let active = true;
    setFailed(false);
    setItems(null);
    async function load() {
      try {
        const response = await request("/restaurants");
        if (!response.ok) throw new Error("Request failed");
        const data = await response.json();
        if (active) setItems(data);
      } catch {
        if (active) setFailed(true);
      }
    }
    load();
    return () => { active = false; };
  }, [request]);

  if (failed) return <p role="alert">Could not load restaurants</p>;
  if (!items) return <p>Loading…</p>;
  const visible = items.filter(item =>
    item.name.toLowerCase().includes(query.trim().toLowerCase()) &&
    (!topOnly || item.rating > 4)
  );

  return (
    <>
      <label>Search restaurants
        <input value={query} onChange={e => setQuery(e.target.value)} />
      </label>
      <button aria-pressed={topOnly} onClick={() => setTopOnly(on => !on)}>
        Top rated
      </button>
      <ul>{visible.map(item => <ItemCard key={item.id} {...item} />)}</ul>
    </>
  );
}
```

Wait for both restaurants to appear before interacting. Check the name that remains and the name that disappears. A count alone could pass with the wrong restaurant.

```jsx title="Body.test.jsx"
import { fireEvent, render, screen } from "@testing-library/react";
import Body from "./Body";
import restaurants from "./resListData.json";

describe("restaurant list", () => {
  beforeEach(async () => {
    const request = jest.fn().mockResolvedValue({
      ok: true,
      json: async () => restaurants
    });
    render(<Body request={request} />);
    expect(await screen.findAllByRole("listitem")).toHaveLength(2);
    expect(request).toHaveBeenCalledWith("/restaurants");
  });

  test("matches part of a name regardless of case", () => {
    fireEvent.change(screen.getByRole("textbox", { name: /search/i }), {
      target: { value: "mOmO" }
    });
    expect(screen.getByText("Momo House")).toBeInTheDocument();
    expect(screen.queryByText("Burger King")).not.toBeInTheDocument();
  });

  test("excludes the boundary rating and restores it on reset", () => {
    const toggle = screen.getByRole("button", { name: "Top rated" });
    fireEvent.click(toggle);
    expect(screen.getByText("Burger King")).toBeInTheDocument();
    expect(screen.queryByText("Momo House")).not.toBeInTheDocument();
    fireEvent.click(toggle);
    expect(screen.getByText("Momo House")).toBeInTheDocument();
  });
});

test("reports an HTTP failure", async () => {
  render(<Body request={async () => ({ ok: false })} />);
  expect(await screen.findByRole("alert")).toHaveTextContent("Could not load");
});
```

Run `npm test -- --runInBand` for both files. Expect two passing suites and four passing tests. Try changing `> 4` to `>= 4` in the component and run again. The boundary test should fail.

## Choose a query

| What you expect | One match | Multiple matches |
| --- | --- | --- |
| Present now | `getByRole` | `getAllByRole` |
| May be absent | `queryByRole` | `queryAllByRole` |
| Appears later | `await findByRole` | `await findAllByRole` |

Prefer a role and accessible name when possible. A placeholder can change independently of the label. Use a test ID when a meaningful accessible query is unavailable.

Testing Library wraps its rendering and event helpers in React’s `act`. Use an asynchronous query to wait for the result of loading. For updates you trigger outside those helpers, such as advancing a fake timer, you may need an explicit `await act(...)` from React.

## Extend the test to your app

- **Setup and cleanup** — Use `beforeEach` and `afterEach` for per-test resources. Reserve `beforeAll` and `afterAll` for setup shared by the suite.
- **[Redux](lets-build-our-store.md)** — Wrap the component in a `Provider` with a fresh store per test. Add an item, then assert the visible cart count.
- **[React Router](finding-the-path.md)** — Render links inside a `MemoryRouter` with routes for both screens. Click a link and assert the destination heading.
- **Watch and coverage** — Use `npm run watch-test` while editing. Run `npm test -- --coverage` to generate a report and ignore `coverage/` in Git.

See the [Testing Library introduction](https://testing-library.com/docs/react-testing-library/intro) and the [Jest setup guide](https://jestjs.io/docs/getting-started) for other project configurations.

## Check your understanding

Why include a restaurant rated exactly 4 in a test for ratings above 4?

??? success "Show answer"
    It catches an accidental `>=` and proves the filter actually excludes a result.

## Continue learning

- Next lesson · [React useRef and DOM references](use-ref.md)
- Related · [Redux Toolkit and store management](lets-build-our-store.md)
