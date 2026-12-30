#!/usr/bin/env python3
"""Write the laptop's enabled plugins to sync/plugins.txt, for cloud sessions to install.

Only plugin names and public GitHub sources are written. Never settings, keys or connections.
Usage: share-plugins.py [--check]   (--check runs the self-test)
"""
import json, os, re, subprocess, sys, urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plugins.txt")
HOSTED = {"anthropic-plugin-directory"}  # comes with Claude, so it has no source to add


def github(url):
    m = re.search(r"github\.com[:/]+([\w.-]+/[\w.-]+?)(?:\.git)?/?$", url or "")
    return m and m.group(1)


def repo_of(source):
    if source.get("ref") or source.get("sha"):
        return None  # the list can't hold a pinned version, and an unpinned copy would be less safe
    if source.get("source") == "github":
        return source.get("repo")
    if source.get("source") == "directory":
        run = subprocess.run(["git", "-C", source["path"], "remote", "get-url", "origin"], capture_output=True, text=True)
        return github(run.stdout.strip())
    return github(source.get("url"))


def is_public(repo):
    try:
        return urllib.request.urlopen(f"https://github.com/{repo}", timeout=15).status == 200
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False  # private or gone: never name it in a public list
        raise


def lines(enabled, markets, public=is_public):
    out, skipped, seen = [], [], {}
    for plugin in sorted(k for k, on in enabled.items() if on):
        market = plugin.rsplit("@", 1)[-1]
        if market in HOSTED:
            out.append(f"- {plugin}")
            continue
        repo = repo_of(markets.get(market, {}).get("source", {}))
        if repo and repo not in seen:
            seen[repo] = public(repo)
        if repo and seen[repo]:
            out.append(f"{repo} {plugin}")
        else:
            skipped.append(plugin)
    return out, skipped


def check():
    markets = {"a": {"source": {"source": "github", "repo": "x/a"}},
               "b": {"source": {"source": "git", "url": "https://github.com/x/b.git"}},
               "pinned": {"source": {"source": "github", "repo": "x/a", "ref": "v1"}},
               "secret": {"source": {"source": "github", "repo": "x/secret"}}}
    enabled = {"one@a": True, "two@b": True, "off@a": False, "hid@secret": True, "lost@gone": True, "fixed@pinned": True,
               "dir@anthropic-plugin-directory": True}
    got = lines(enabled, markets, lambda r: r != "x/secret")
    assert got == (["- dir@anthropic-plugin-directory", "x/a one@a", "x/b two@b"], ["fixed@pinned", "hid@secret", "lost@gone"]), got
    print("ok")


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    home = os.path.expanduser("~/.claude")
    enabled = json.load(open(f"{home}/settings.json")).get("enabledPlugins", {})
    markets = json.load(open(f"{home}/plugins/known_marketplaces.json"))
    out, skipped = lines(enabled, markets)
    if not out:
        sys.exit("No plugins found, so the list was left as it was.")
    with open(OUT, "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"{len(out)} plugins listed" + (f"; left out because the source is private, pinned or unknown: {', '.join(skipped)}" if skipped else ""))
