# docs.rajandangi

Welcome to the documentation site for Rajan Dangi's projects. This repository contains detailed guides, technical references, and tutorials on PHP, React, modern JavaScript tooling, and more, all built using MkDocs and the Material theme.

## Run it locally

You need Python 3.11.5 or later.

1. Create a virtual environment and install MkDocs and its theme. You only do this once.

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   On Windows, activate it with `.venv\Scripts\activate`.

2. Start the site.

   ```bash
   mkdocs serve
   ```

3. Open <http://127.0.0.1:8000>. The page reloads when you save a file in `docs/`, `includes/`, `overrides/` or `mkdocs.yml`. After a change in `scripts/lessons.py`, stop the server with Ctrl+C and start it again.

In a new terminal, run `source .venv/bin/activate` before `mkdocs serve`.

## Check your changes

Use Node.js 22 or 24 for the example checks. From the repository root, run

```bash
mkdocs build --strict
node --check docs/javascripts/lessons.js
python scripts/check_docs.py
```

The checks lint lesson headings and code fences, validate JSON examples, follow local links in the built site and run selected JavaScript examples. Only run examples from a checkout you trust. Pull requests run these checks with read-only permissions. A push to `production` deploys after they pass.

## Add a lesson

Give each lesson a title, a unique description and one H1. Introduce the problem and prerequisites, show a runnable example with its expected result, then add a practice question with a collapsible answer and links to related lessons. Add the lesson to its topic index and to `nav` in `mkdocs.yml`.

For an editable example, wrap one JavaScript fence in `<div class="playground" markdown>` with blank lines around the fence. The runner supports console output and awaited promises, with a three-second limit and no DOM or network access. Add the expected output to the checks.

Keep published URL aliases in `scripts/lessons.py`. The build uses Git history for update dates and the file modification date for local changes. Reading times assume 200 words per minute.
