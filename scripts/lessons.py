"""Lesson metadata and permanent aliases for published URLs."""

import re
import subprocess
from datetime import date
from pathlib import Path

ALIASES = {
    "javascript/event-deligation": "event-delegation",
    "javascript/setTimeout-and-closures": "timers-and-closures",
    "javascript/let-const-and-Temporal-Dead-Zone": "temporal-dead-zone",
    "nodejs/libuv-&-async-io": "libuv-and-async-io",
    "nodejs/module-export-&-require": "commonjs-and-es-modules",
    "react/useMemo": "use-memo",
    "react/useRef-hook": "use-ref",
}


updated = {}


def on_pre_build(config):
    """Read history once per build. A source archive may have no Git dates."""
    updated.clear()
    try:
        history = subprocess.check_output(
            ["git", "log", "--format=%cs", "--name-only", "--", "docs"],
            cwd=Path(config.config_file_path).parent,
            stderr=subprocess.DEVNULL, text=True,
        )
        changed = subprocess.check_output(
            ["git", "diff", "--name-only", "HEAD", "--", "docs"],
            cwd=Path(config.config_file_path).parent,
            stderr=subprocess.DEVNULL, text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return
    stamp = None
    for line in history.splitlines():
        if line.startswith("docs/"):
            updated.setdefault(line[5:], stamp)
        elif line:
            stamp = line
    for path in changed.splitlines():
        updated.pop(path.removeprefix("docs/"), None)


def on_page_content(html, page, config, files):
    path = page.file.src_uri
    if path.split("/")[0] not in {"javascript", "react", "nodejs", "php"}:
        return
    if path.endswith("/index.md"):
        return

    # Omit diagram labels and markup from the word count.
    content = re.sub(r"<svg\b.*?</svg>", "", html, flags=re.S)
    words = re.sub(r"<[^>]+>", "", content).split()
    minutes = max(1, (len(words) + 199) // 200)
    info = f"{minutes} min read"
    stamp = updated.get(path) or date.fromtimestamp(Path(page.file.abs_src_path).stat().st_mtime).isoformat()
    info += f' · Updated <time datetime="{stamp}">{date.fromisoformat(stamp):%b %d, %Y}</time>'
    return html.replace("</h1>", f'</h1><p class="lesson-info">{info}</p>', 1)


def on_post_build(config):
    for old, slug in ALIASES.items():
        folder = Path(config.site_dir) / old
        folder.mkdir(exist_ok=True, parents=True)
        url = f"../{slug}/"
        (folder / "index.html").write_text(
            f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Lesson moved</title>
<link rel="canonical" href="{url}">
<script>location.replace("{url}" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0;url={url}">
</head><body><a href="{url}">Open the lesson</a></body></html>
""", encoding="utf-8")
