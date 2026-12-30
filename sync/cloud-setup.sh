#!/usr/bin/env bash
# Runs on each new cloud machine, before Claude starts: installs the plugins listed in plugins.txt.
# One plugin failing never stops a session from starting, so this always ends with success.
list=$(cat "${1:-/dev/stdin}")
command -v claude >/dev/null || { echo "claude isn't available yet, so no plugins were installed"; exit 0; }
awk '$1 != "-" && NF == 2 && !seen[$1]++ { print $1 }' <<<"$list" | while read -r repo; do
  timeout 60 claude plugin marketplace add "$repo" </dev/null >/dev/null 2>&1 || echo "couldn't add $repo"
done
awk 'NF == 2 { print $2 }' <<<"$list" | while read -r plugin; do
  timeout 60 claude plugin install "$plugin" </dev/null >/dev/null 2>&1 && echo "installed $plugin" || echo "FAILED $plugin"
done
exit 0
