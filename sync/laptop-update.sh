#!/usr/bin/env bash
# Run by Claude Code on this laptop when a session starts: if the plugins changed, push the new list.
# Usage: laptop-update.sh <product-team folder>
# Run an installed copy, never the one in the repo: this pulls from GitHub, and pulled code must not run by itself.
# It pushes only plugins.txt, and only when nothing else here is waiting to be pushed.
here=$(cd "$(dirname "$0")" && pwd)
cd "${1:?}" || exit 0
[ "$here" != "$PWD/sync" ] || { echo "Run the installed copy instead"; exit 1; }
[ "$(git branch --show-current)" = main ] || exit 0
git pull -q --ff-only 2>/dev/null || exit 0
[ "$(git rev-parse HEAD)" = "$(git rev-parse '@{u}')" ] || exit 0
git diff --cached --quiet || exit 0
"$here/share-plugins.py" sync/plugins.txt >/dev/null 2>&1 || { git checkout -q -- sync/plugins.txt; exit 0; }
git diff --quiet -- sync/plugins.txt && exit 0
git commit -qm "Update the plugin list from the laptop" -- sync/plugins.txt && git push -q
exit 0
