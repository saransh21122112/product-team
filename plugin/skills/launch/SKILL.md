---
name: launch
description: Take an app to the Google Play Store or Apple App Store - choose the account, prepare the build, listing, privacy pages and form answers, and guide the user through the steps only they can do. Use when the user wants an app on a store, asks what a store needs, or a store rejected the app.
argument-hint: which app, and which store
---

# Launch

The app and store: $ARGUMENTS

Store rules change. Have the `researcher` open the store's own current pages for every rule below, and give the user the links.

## 1. Settle these first

They are slow or can't be undone, so check them before touching the app.

| Question | Why |
|---|---|
| Does the product need a licence or a licensed partner? | Without one, release only the parts that are legal and useful alone. Leave the rest out of the build, not behind a "demo" label |
| Personal or organization account? | Money, health and similar apps can need an organization account. That needs a registered company and can take weeks |
| What is the final app ID? | It can never change after the first upload. No "demo" or "test" in it |
| Who holds the signing key, and where is the copy? | Losing it can stop updates. Never put it in the repo |

## 2. Prepare

- **Build:** the store's file type, the required system version, a raised build number and no test buttons. Read the finished file to see its app ID, permissions and signature: libraries add permissions nobody asked for. Remove each one the app doesn't use.
- **Privacy:** a public privacy page that matches what the app really sends, and an easy way to delete details. An app with accounts needs deletion in the app and on the web. Watch the app's network traffic; don't rely on memory.
- **Listing:** name, short and full description, icon, banner and screenshots in the store's sizes. Show only what this build does. No promise the product can't keep today.
- **Forms:** an answer for every question, written from what the build does. Give the reviewer a test login if there is one.
- **Check:** the `checker` walks through the store build itself on a phone or emulator, offline too, and tries links to every screen that was left out.

## 3. Hand over

Write one numbered list in the project: what the user does, what to paste or upload, and how long each step can take. The user creates the account, pays, proves who they are, accepts terms and presses submit. Never do those for them.

Release order: internal test, closed test, review, a small share of users, then everyone. After each step, read crash reports and reviews before going on.

If the store rejects it, get the exact message, open the rule it names and fix that. Don't argue or resubmit unchanged.
