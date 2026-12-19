title: Spec Driven Development with AI agents · Rico
description: Spec Driven Development with AI agents: a written spec with numbered requirements is the source of truth, and every plan, line of code, review and test goes back to it.
nav: Spec Driven Development with AI agents

# Spec Driven Development with AI agents

AI agents write code fast. The hard part is knowing, six months later, what the code was supposed to do and why. Spec Driven Development answers that: a written spec is the source of truth, it lives in your repository, and everything the agents produce goes back to one of its requirements.

Rico is a free, open source (MIT) tool that installs this way of working in the AI tool you already use: Claude Code, OpenCode, Codex and others.

## What Spec Driven Development means

- **The spec comes first.** It says what the feature must do, as numbered requirements (`R-1`, `R-2`…). Each has criteria you can check without reading the code.
- **The spec stays.** It is committed with the code, follows your branches and reaches your team. A ticket is thrown away once delivered; the spec is not.
- **Everything is traced.** Each step of a plan names the requirements it covers. The review is done against the spec. The acceptance tests come from its criteria. The pull request lists the requirements delivered.

## How it runs with Rico

1. `/rico-spec <feature>`: an agent writes the spec, another checks it, and you validate it.
2. `/rico-plan <ticket>`: every step of the plan names the requirements it covers.
3. `/rico-do <ticket>`: the agents write all the code.
4. The review is done against the spec, the tests come from its criteria, and the pull request lists what was delivered.

Nothing is committed, pushed or published without your yes, here as everywhere in Rico.

## A spec that remembers why

Each spec ends with its history: one line per requirement added, changed or removed, with the date, the ticket and the reason.

| Date | Ticket | What changed | Why |
|---|---|---|---|
| 2026-03-02 | SHOP-212 | R-4 changed (was: "a basket expires after 24 h") | Legal asked for 7 days |
| 2026-01-15 | SHOP-180 | created: R-1 to R-5 | First version |

A line is written only when you validate the change, and is never rewritten. Later, it answers "why does it work this way?" without digging in git.

## You already have code

Most projects do not start from a blank page. Rico has two commands for that:

- `/rico-spec import` gives a spec to a feature that already exists. Rico reads your documents and your code, shows where they agree and where they contradict each other, and you settle each contradiction. Your documents are never modified.
- `/rico-spec audit` checks that the code still does what the spec says, requirement by requirement. For each gap you decide: fix the code, change the spec, or later.

## Small changes do not need the spec

Ask one question: after this change, does the spec still say the truth without being edited? A bug fix, a refactor or a dependency update does not touch it: `/rico-quick` is enough. If what the feature must do changes, start with `/rico-spec`. The review protects you: a small change that turns out to change a behavior is blocked and sent back to the spec.

## Spec or ticket: which one for you

Rico works in two ways, and you choose at `rico install`. You can change later with `rico mode sdd` or `rico mode agentic`.

| | Agentic workflow | Spec Driven Development |
|---|---|---|
| The source of truth | the ticket | a written spec |
| What stays after delivery | the code and the tests | the code, the tests and the spec |
| What goes in your repository | nothing | the specs, the architecture and the rules, after your validation |
| A good fit when | tickets are clear and short-lived | a feature lives long and must stay documented |

## Try it

Install Rico, choose "Spec Driven Development" when it asks for the way of working, then open your AI tool and run `/rico-init`, then `/rico-spec` on a first feature.

To go further: [the two ways of working in detail](../docs/spec-driven-development.md), or Rico for [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) and [Codex](guides/codex.md).
