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

3. Open <http://127.0.0.1:8000>. The page reloads when you save a file in `docs/` or `mkdocs.yml`. After a change in `overrides/`, stop the server with Ctrl+C and start it again.

In a new terminal, run `source .venv/bin/activate` before `mkdocs serve`.

To check for broken links and settings before you push:

```bash
mkdocs build --strict
```
