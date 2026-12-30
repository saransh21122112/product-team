#!/usr/bin/env bash
# Run by Claude Code on this laptop when a session starts: if the plugins changed, push the new list.
# It pushes only plugins.txt, and only when nothing else here is waiting to be pushed.
cd "$(dirname "$0")/.." || exit 0
[ "$(git branch --show-current)" = main ] || exit 0
git pull -q --ff-only 2>/dev/null || exit 0
[ "$(git rev-parse HEAD)" = "$(git rev-parse '@{u}')" ] || exit 0
git diff --cached --quiet || exit 0
${SHARE:-sync/share-plugins.py} >/dev/null 2>&1 || { git checkout -q -- sync/plugins.txt; exit 0; }
git diff --quiet -- sync/plugins.txt && exit 0
git commit -qm "Update the plugin list from the laptop" -- sync/plugins.txt && git push -q
exit 0
