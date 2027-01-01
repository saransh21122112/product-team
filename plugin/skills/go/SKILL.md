---
name: go
description: Take a product job from request to a tested pull request, and a test version online where the project allows it, using the researcher, builder, checker, writer and outreach agents. Use when the user gives a new product idea, asks for a feature, fix or improvement to be done end to end, says "continue" or "what's next" on a project with a STATUS.md, or asks to release something the team built.
argument-hint: what you want done, or "new idea: ..."
---

# Go

The job: $ARGUMENTS

If that is empty, use the user's message. If they only want to know where things stand, answer from `STATUS.md` and stop.

For an approved job with several separate parts, or when the user is away, use the `big-job` skill to split it across sessions and agents. Don't ask again first.

You run the job from the main chat, because only you can ask the user questions. The user is probably on a phone: keep messages short, use plain words, and don't make them ask for progress.

## 1. Read before planning

Read the project's `CLAUDE.md`, `STATUS.md`, open pull requests and the code the job touches. Reuse the project's own skills, scripts, tests and workflows.

Find the line `Team limit:` in `CLAUDE.md`. It says how far you may go without asking:

| Limit | You may do without asking |
|---|---|
| `ask` | Work and commit on a local branch. Ask before each push |
| `pull request` | Also push that branch and open a pull request |
| `test version` | Also put it on a free test address that is separate from the live one |

The project's rules can also name more that is approved, such as merging into a shared test branch once the checks pass. Follow those as written, and no wider.

With no line, use `pull request` for an existing project and `test version` for a new one. The user can change the limit for one job in their message. If the project's other rules are stricter, follow those.

**Always ask first, whatever the limit, unless the project's rules name it as approved:** merging, pushing to the main branch, live deploys, live database changes, anything public or sent to a person, spending money, and creating accounts or keys. Name the exact action and target when you ask. A yes covers that action only. Use the services the user has already connected without asking for access again, but access isn't approval. If a platform permission check blocks something, say so and stop there; don't look for another way round.

## 2. Agree the plan

Send one short message: what you'll do, "done when" as a checklist someone could test, the limit you're using, and what you're leaving out. Ask only what changes the work and can't be found in the project. Wait for a yes, unless the user already approved this job and its scope. Later, a question that blocks only part of the work doesn't stop the rest.

For a new idea, first have the `researcher` check who has the problem, what they use now, and any law or cost that could stop it. Settle these before anything is built, because finding out later means rebuilding:

- **Licence:** does any part need one, and who would hold it?
- **Partner:** which company must say yes before this can be real? Draft that contact now, not after the build.
- **Real on day one:** which part is useful without the licence or partner? Build that first.
- **Store:** if it's an app, which kind of store account, and what is the final app ID?

Then propose the smallest version that proves the idea. Real money, identity documents and regulated services such as insurance, lending or health start as clearly labelled test mode.

A small fix needs only the plan message, the builder and the checker. Don't use an agent that has nothing to do.

## 3. Build and check

1. Create a branch. Never work on the main branch, except that an empty repo needs a first commit there: ask for that push.
2. Give the `builder` one piece at a time: the goal, its "done when" items, the relevant files and the project's rules. Agents can't see this chat, so include everything they need. Builders may run together if their files don't overlap: give each its own git worktree, and let only one at a time write database migrations.
3. Use the `writer` for website words, pitches, post drafts and documents. For social posts or a company page, follow the `social` skill, which starts with a posting plan.
4. Use `outreach` to find partners, funders or first customers and draft the emails. It can't send. You send only after the user has seen the exact text, every recipient and any attachment, and said yes. Send the first one alone, open the sent copy to check its text, links and attachment, then send the rest. Check for bounces. Follow-ups need a new yes.
5. Give the `checker` the "done when" list and the branch. It must be a fresh agent, not the builder, because a builder tends to trust its own work.
6. Send real failures back to a builder. After three failed rounds, stop and tell the user what fails, what was tried and what you suggest.

Send a one-line update when each stage ends. For a long build, wait for it and report the result; don't leave the user to ask.

## 4. Hand over

1. Update `STATUS.md` (below) in the same branch and commit.
2. Go as far as the limit allows: push, open the pull request, watch its checks and fix what they find.
3. For a test version, prefer the project's existing host, then a free preview from a connected host. Use a separate test database with made-up data, never the live one. If there's no separate test address, say so and stop at the pull request. Open the address yourself and try the main path before calling it working.
4. Finish with one message:

```
Done: <what now works>
Look: <pull request link> · <test address>
Tested: <what ran and the result>
Not tested: <what and why>
Needs your yes: <each action waiting, or "nothing">
```

Say "built", "in a pull request", "on the test address" or "live" exactly as it is. Never report a check you didn't see pass.

## Releasing

For an app store, use the `launch` skill.

When the user says to release, list the exact steps in order (usually merge, database change, server, website, app build) and ask once for that list. Stop at the first failure and say how to go back. After each deploy, check that the live address responds and the changed part works. Leave signing keys where they are: if a step needs a key that lives on the user's computer, tell them to start it there or through Remote Control.

## STATUS.md

One page at the root of the project, so that a new session can continue without this chat. Replace old lines; git keeps the history. No passwords, keys or private details.

```
# Status
Updated: <date>
## Live now
## Done, not released
## Next
## Waiting on you
## Lessons
```

Under Lessons, add one dated line when the user corrects you, a check fails for a reason worth remembering, or something took far longer than it should. Say what to do differently. The `learn` skill reads these to improve the team, and removes nothing, so drop lines that are already in `CLAUDE.md`.
