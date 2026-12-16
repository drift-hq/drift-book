#!/usr/bin/env bash
# Build both books and the landing page into ./site
#
#   ./build.sh             build everything
#   SITE_URL=/drift-book ./build.sh     build for hosting under a sub-path
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v mdbook >/dev/null 2>&1; then
    echo "mdbook is not installed. Run: cargo install mdbook" >&2
    exit 1
fi

SITE_URL="${SITE_URL:-}"
rm -rf site
mkdir -p site

for book in user-guide developer-guide; do
    echo "==> $book"
    MDBOOK_OUTPUT__HTML__SITE_URL="${SITE_URL}/${book}/" mdbook build "$book" -d "$PWD/site/${book}"
done

cp landing/index.html site/index.html
touch site/.nojekyll
echo "Done. Open site/index.html (or run: python3 -m http.server -d site)"
