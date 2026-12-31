"""Check Markdown, built local links, JSON and selected runnable examples."""

import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml

SITE = Path("site")
TOPICS = ("javascript", "react", "nodejs", "php")
EXPECTED = {
    "how-javascript-works": "undefined\n10",
    "closures": "1\n2",
    "map-filter-reduce": "[ 4, 8 ]",
    "promises-async-await": "false\nReady",
}


def check_source():
    descriptions = set()
    examples = set()
    for path in sorted(Path("docs").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if text.count("```") % 2:
            raise ValueError(f"{path}: unpaired code fence")
        for block in re.findall(r"(?ms)^[ \t]*```json\b[^\n]*\n(.*?)^[ \t]*```", text):
            try:
                json.loads(block)
            except ValueError as error:
                raise ValueError(f"{path}: {error}") from error

        if path.parts[1] not in TOPICS:
            continue
        _, header, body = text.split("---", 2)
        meta = yaml.safe_load(header)
        if not meta["title"] or not meta["description"] or meta["description"] in descriptions:
            raise ValueError(f"{path}: missing title or non-unique description")
        descriptions.add(meta["description"])
        if len(re.findall(r"^# .+", body, re.M)) != 1:
            raise ValueError(f"{path}: expected one top-level heading")
        if path.stem != "index" and not re.search(r"\]\([^)]+\.md\)", body):
            raise ValueError(f"{path}: missing related lesson")

        if '<div class="playground"' in body:
            code = body.split('<div class="playground"', 1)[1].split("</div>", 1)[0]
            example = code.split("```", 2)[1].split("\n", 1)[1]
            run_node(example, EXPECTED[path.stem])
            examples.add(path.stem)
    if examples != EXPECTED.keys():
        raise ValueError(f"Missing playgrounds: {EXPECTED.keys() - examples}")
    print(f"Checked {len(descriptions)} topic pages and {len(examples)} playgrounds")


def run_node(source, expected, mode="module"):
    result = subprocess.run(
        ["node", f"--input-type={mode}"], input=source, text=True,
        stdout=subprocess.PIPE, check=True, timeout=5,
    )
    if result.stdout.strip() != expected:
        raise ValueError(f"Expected {expected!r}, received {result.stdout!r}")


def check_examples():
    loop = Path("docs/nodejs/libuv-and-event-loop.md").read_text(encoding="utf-8")
    code = loop.split('```javascript title="order.cjs"\n')[1].split("```")[0]
    run_node(code, "tick\npromise", "commonjs")
    run_node(code, "promise\ntick")
    memo = Path("docs/react/use-memo.md").read_text(encoding="utf-8")
    prime = memo.split('```js title="prime.js"\n')[1].split("```")[0]
    run_node(prime + "\nconsole.log([0,1,6,7,50001].map(findNthPrime))",
             "[ null, 2, 13, 17, null ]")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        if tag in ("a", "link", "img", "script"):
            link = attributes.get("href") or attributes.get("src")
            if link:
                self.links.append(link)


def check_site():
    if not (SITE / "index.html").exists():
        raise ValueError("Run mkdocs build --strict first")
    pages = {"/" + path.relative_to(SITE).as_posix(): Page(path)
             for path in SITE.rglob("index.html")}
    for source, page in pages.items():
        for link in page.links:
            url = urlsplit(urljoin(source, link))
            if url.scheme or url.netloc:
                continue
            target = unquote(url.path)
            if target.endswith("/"):
                target += "index.html"
            if target in pages:
                if not url.fragment or unquote(url.fragment) in pages[target].ids:
                    continue
            elif (SITE / target.lstrip("/")).is_file():
                continue
            raise ValueError(f"{source}: broken link {link}")
    print(f"Checked local links in {len(pages)} built pages, including redirects")


if __name__ == "__main__":
    check_source()
    check_examples()
    check_site()
