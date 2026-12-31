#!/bin/sh
# Run with mkdocs serve running. Requires the agent-browser CLI and Chromium.
set -eu
session=$(agent-browser session id --scope worktree --prefix docs-search-test)
browser() {
  agent-browser --session "$session" "$@"
}
trap 'browser close >/dev/null' EXIT

browser open
browser set device "iPhone 14"
browser open http://127.0.0.1:8000/
browser click '.md-header__button[for="__search"]'
browser wait --fn 'document.activeElement.matches(".md-search__input")'

# Wait for a real result first. The initial index load also reads the query,
# which can hide a missing input event if we insert the text too soon.
for key in r e d u x; do
  browser press "$key"
done
browser wait --fn 'document.querySelector(".md-search-result__list a")?.pathname === "/react/lets-build-our-store/"'

# Insert the whole query without a keydown or keyup, as a phone keyboard can.
browser fill '.md-search__input' "JavaScript closures"
if ! browser wait --timeout 3500 --fn 'document.querySelector(".md-search-result__list a")?.pathname === "/javascript/closures/"'; then
  browser get value '.md-search__input'
  browser get text '.md-search-result__meta'
  exit 1
fi
browser get text '.md-search-result__meta'

# The panel slides into place, so the input can still cover Clear's tap point.
browser wait --fn 'document.querySelector(".md-search__inner").getAnimations({ subtree: true }).length === 0'
browser find role button click --name "Clear"
browser wait --timeout 3500 --fn 'document.querySelector(".md-search__input").value === "" && !document.querySelector(".md-search-result__list a")'
browser keyboard inserttext "JavaScript closures"
browser wait --timeout 3500 --fn 'document.querySelector(".md-search-result__list a")?.pathname === "/javascript/closures/"'
