# Product team

Five agents and a few commands that take a product job from request to tested pull request. They ask before anything public or permanent.

## Start a job

**Phone or browser, computer off:** Claude app > Code > pick the project's repo. A new idea needs its own GitHub repo first; an empty one is fine.
**Laptop:** open the project folder in Claude Code.
**Phone, using your computer's files and keys:** run `claude remote-control` in the project folder and leave the computer on. Then pick the computer in the Claude app.

```
/product-team:go new idea: a rent receipt app for tenants
/product-team:go let members change their phone number
/product-team:go continue
/product-team:go release the open pull request
```

For a big job while you're away: `/product-team:big-job`. It splits the work across cloud sessions and agents, keeps the plan, rules and progress in the project's repo, and lets a relay take over from a session that has stopped.

For one agent alone, ask by name: "use the checker on this branch". The others are `researcher`, `builder`, `writer` and `outreach`, which finds partners and drafts emails but can't send them.

To put an app on a store: `/product-team:launch`.

To plan social posts, draft them and improve a company page: `/product-team:social`. It writes a four-month plan first and never posts without your yes.

## How far it goes by itself

Put one line in the project's `CLAUDE.md`:

```
Team limit: pull request
```

- `ask`: asks before every push
- `pull request`: pushes a branch and opens a pull request. Used when an existing project has no line
- `test version`: also puts it on a separate test address. Used for new projects

For one job, say it in the message: "...and stop before pushing". Merging, live deploys, live data, public posts, spending and new accounts need your yes, unless the project's own rules name one as approved. A connected service can be used, but that isn't a yes for any of these. These are instructions to Claude, not a technical lock.

## Keep the phone in step with the laptop

**Plugins.** A copy of `sync/laptop-update.sh` and `sync/share-plugins.py` in `~/.claude/product-team-sync/` runs when Claude Code starts on the laptop. After changing either script, read the change and copy it there by hand: code from GitHub never runs on the laptop by itself. If plugins changed, it pushes their names to `sync/plugins.txt`. Each new cloud machine installs that list, through this setup script in the cloud environment's settings:

```
git clone -q --depth 1 https://github.com/saransh21122112/product-team /tmp/product-team && /tmp/product-team/sync/cloud-setup.sh /tmp/product-team/sync/plugins.txt || true
```

Claude keeps the prepared machine for about two days, so a new plugin can take that long to reach the phone.

**Connections.** Add them at claude.ai/customize/connectors, not on the laptop. They then work on the phone and the laptop. A connection added only on the laptop can't be copied, because its sign-in stays there.

**Projects.** Only projects on GitHub can be opened from the phone.

## Learn from your projects

`/product-team:learn` reads the lessons in your projects and opens a pull request here with proposed changes. Nothing changes until you merge it.

## Change the team

Edit the files in `plugin/skills/` and `plugin/agents/`, raise `version` in `plugin/.claude-plugin/plugin.json`, and run `claude plugin validate plugin`. Then ask Claude Code to "save this plugin to my claude.ai account".
