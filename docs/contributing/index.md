---
description: Set up the docs locally, preview changes and send a pull request.
title: Contributing to docs.rajandangi
icon: material/hand-coin
---

## Introduction
Contributions are always welcome. Also, if you have any confusion,
please feel free to create an issue.


### Key information

* The documentation source files are inside `docs/` directory.
* The source files are written in `Markdown`.
* The HTML documentation site is built using [mkdocs](http://www.mkdocs.org),
  a Python package to build documentation.


## How to contribute

### Fork it, clone it

Fork the [docs repo](https://github.com/rajandangi/docs.rajandangi.com.np) by using the
Github interface.

Clone that fork into your development machine.

```bash
git clone git@github.com:<YOUR_USERNAME>/docs.rajandangi.com.np.git
```

### Locally building and serving

Install MkDocs and its theme, Material for MkDocs. `requirements.txt` sets
the versions, and the live site uses the same ones.

```bash
pip install -r requirements.txt
```

To serve the docs locally, run:

```bash
mkdocs serve
```

This will build and host the `.md` files in `http://localhost:8000`. It will also
live reload the page when you make changes in the source files.

### Pushing changes

Once you've made necessary changes, push it to your forked repository by running:

```bash
git push origin main
```

After you've done this, you need to ask us to merge your changes to the main repo.
Github provides pull request feature to accomplish that.

Go to the [pull requests](https://github.com/rajandangi/docs.rajandangi.com.np/pulls)
tab of the main repo.

You'll notice a big green, **New pull request** button on the top right side of the
page. Click on that button and follow from there.
I review each pull request before I merge it.
