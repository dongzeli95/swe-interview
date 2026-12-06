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

rm -rf "$root/_book"
"$root/node_modules/.bin/honkit" build "$tmp" "$root/_book"
