#!/bin/bash
# Build the HonKit site into ./_book.
# Source notes stay untouched: GitBook.com-only `{% embed url="..." %}` tags are
# rewritten to plain Markdown links in a temporary copy, since HonKit can't render them.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

tar -C "$root" --exclude=node_modules --exclude=_book --exclude=.git -cf - . | tar -C "$tmp" -xf -

find "$tmp" -name '*.md' -print0 | xargs -0 perl -pi -e 's/\{%\s*embed\s+url="([^"]+)"\s*%\}/[$1]($1)/g'

# Rebuild algorithm/*/md pages from cpp/ + python/ sources so each page has every language.
node "$root/scripts/gen-lang-pages.mjs" "$tmp"

rm -rf "$root/_book"
"$root/node_modules/.bin/honkit" build "$tmp" "$root/_book"

# Replace HonKit's built-in search with Pagefind: index only the page content
# (not the sidebar), inject the search UI into every page, then build the index.
export PF_UI="$root/scripts/search.html"
export LANG_UI="$root/scripts/lang.html"
find "$root/_book" -name '*.html' -print0 | xargs -0 perl -pi -e '
  BEGIN { local $/; open F, "<", "$ENV{PF_UI}" or die; $ui = <F>; close F; open G, "<", "$ENV{LANG_UI}" or die; $ui .= <G>; close G }
  s/<section class="normal markdown-section"/<section class="normal markdown-section" data-pagefind-body/;
  s/<\/body>/$ui<\/body>/;
' 
"$root/node_modules/.bin/pagefind" --site "$root/_book" --quiet
