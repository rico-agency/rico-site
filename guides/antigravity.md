title: Rico for Antigravity: agent skills for your tickets
description: Install Rico in Antigravity: skills that analyze a ticket, plan it, code it, review it and prepare the pull request. Written from Antigravity's documentation, not yet run.
nav: Rico for Antigravity

# Rico for Antigravity

Antigravity runs agents that plan and code on their own. Rico gives them a way of working you control: an analysis of the ticket, a plan you validate, a review, tests, and a pull request that waits for your yes.

Rico is free and open source (MIT).

## Where Rico stands with Antigravity

Be aware of this before you install: Rico's reference tools are Claude Code, OpenCode and Codex. Its files for Antigravity are written from Antigravity's public documentation and **have not been run in Antigravity yet**. Folders, file formats and behavior may not match. The first time, follow the [five-point checklist](../docs/ai-tools.md#first-run-in-an-ai-tool), and please [report](https://github.com/rico-agency/rico-agent/issues) what does not match: it is the fastest way to make Antigravity a reference tool.

## What you get in Antigravity

Antigravity has skills, but no custom agents or commands of the kind Rico uses elsewhere. So Rico installs everything as skills, in `.agents/skills`:

| What Rico has | In Antigravity |
|---|---|
| Its commands: `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… | One skill per command, of the same name: `rico-build`, `rico-quick`… |
| Its eleven agents: analyst, architect, dev, reviewer, qa… | One skill per role: `rico-role-analyst`, `rico-role-reviewer`… |

The rest of the documentation writes `/rico-build`: in Antigravity, use the skill `rico-build`.

## Install

You need Antigravity, Node, Python 3.9 or later and git, on macOS, Linux or Windows.

In the git repository of your project:

```sh
npx rico-agent install
```

The other `rico` commands of this page run the same way, as `npx rico-agent <command>`. To type `rico <command>` instead, install it once: `npm install -g rico-agent`.

Choose Antigravity when Rico asks for your AI tool. Rico tells you it has not been run yet. Nothing is written before the final confirmation.

## Your first ticket

Open Antigravity in the project and use these skills, in this order:

1. `rico-init`, once per project. Rico reads your code and writes down how the project works.
2. `rico-quick`, with a sentence such as "fix the typo on the login page", for a first small change.
3. `rico-build`, with a ticket key or a sentence, for a full ticket: analysis, plan, code, review, tests, pull request.

Lost? The skill `rico-help` says what to do next.

## What to know with Antigravity

- **One model for every role.** Antigravity has no model per agent: each role is a skill and runs on the model of your session.
- **Read-only is an instruction, not a lock.** A role such as the reviewer is told not to write, but nothing in the tool removes its ability to. Keep Antigravity's own confirmation prompts on.
- **Asking before a push.** `rico guard` can add permission rules to `~/.gemini/antigravity-cli/settings.json`, next to yours and after a backup, so that the tool asks you before a `git push` or a pull request. That file covers all your projects, so Rico writes it only on your explicit yes. See [Ask before a push](../docs/cli.md#ask-before-a-push).
- **Your repository stays clean.** Rico's files live in `~/.rico/`. Your repository only gets links in `.agents/`, hidden from git on your machine.

## What Rico does not do

- It does not replace Antigravity, and it does not call any model itself: the skills run in your Antigravity session.
- It never commits, pushes or opens a pull request on its own. Each of these waits for your "Validate".
- It does not install Antigravity, log in for you or keep a token.

## Use another tool too

The same work also installs in [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) and [Codex](guides/codex.md), the three tools Rico is checked against. `rico tool claude` switches a project to another tool without losing its notes, rules or tickets.

To go further: [how Rico works](../docs/how-it-works.md), [every command in detail](../docs/commands.md), or [Spec Driven Development with AI agents](guides/spec-driven-development.md).
