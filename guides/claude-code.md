title: Rico for Claude Code: a team of agents for your tickets
description: Install Rico in Claude Code: eleven subagents and slash commands that analyze a ticket, plan it, code it, review it and prepare the pull request. You validate each stop.
nav: Rico for Claude Code

# Rico for Claude Code

Claude Code can already write code. What it does not give you is a way of working: who analyzes the ticket, who plans, who reviews, and where the work stops to ask you. Rico adds that. It installs a team of subagents and slash commands in Claude Code, and you keep the last word at each stop.

Rico is free and open source (MIT). Claude Code is one of its three reference tools: Rico is built and checked against it first.

## What you get in Claude Code

| In Claude Code | What Rico installs |
|---|---|
| Subagents, in `.claude/agents` | Eleven agents, each with one job: `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Slash commands, in `.claude/commands` | `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… |
| Skills, in `.claude/skills` | The procedure behind each command |

Everything is named `rico-<name>`, so nothing takes the name of a command Claude Code already has, such as `/review`.

## Install

You need Claude Code, Node, Python 3.9 or later and git, on macOS, Linux or Windows.

In the git repository of your project:

```sh
npx rico-agent install
```

The other `rico` commands of this page run the same way, as `npx rico-agent <command>`. To type `rico <command>` instead, install it once: `npm install -g rico-agent`.

Choose Claude Code when Rico asks for your AI tool. Press Enter to keep the other defaults. Nothing is written before the final confirmation.

## Your first ticket

Open Claude Code in the project and type:

1. `/rico-init`, once per project. Rico reads your code and writes down how the project works: its parts, its commands, its conventions.
2. `/rico-quick fix the typo on the login page`, for a first small change: a short plan, the code, a review.
3. `/rico-build PROJ-123`, for a full ticket: analysis, plan, code, review, tests, pull request.

A ticket can be a key from Jira, Linear or GitHub issues, or a plain sentence. Lost? `/rico-help` says what to do next.

## What makes it fit Claude Code

- **Each agent has its model.** By default, the hardest work (analysis, architecture, review) goes to Opus and everyday code to Sonnet. `rico install` shows the table before installing, and `rico models choose` changes it.
- **The reviewer cannot write.** The agents that must only read, such as `rico-reviewer`, are installed without the tools that write files. After a review, `git status` shows no change.
- **Claude Code itself asks before a push.** `rico guard` adds permission rules to `.claude/settings.local.json`, for this project only: before a `git push` or a pull request, Claude Code asks you, whatever the model decided. See [Ask before a push](../docs/cli.md#ask-before-a-push).
- **It cannot quietly rewrite your tests.** Once you validate the expected tests, `rico expect lock` makes them read-only and adds rules so that Claude Code refuses to edit them. These rules follow its documentation and are not checked in a real run yet. See [Lock the expected tests](../docs/cli.md#lock-the-expected-tests).
- **Your repository stays clean.** Rico's files live in `~/.rico/`. Your repository only gets links in `.claude/`, hidden from git on your machine: `git status` does not change and your team sees nothing.

## What Rico does not do

- It does not replace Claude Code, and it does not call any model itself: the agents run in your Claude Code session, on your plan.
- It never commits, pushes or opens a pull request on its own. Each of these waits for your "Validate".
- It does not install Claude Code, log in for you or keep a token.

## Use another tool too

The same agents and commands also install in [OpenCode](guides/opencode.md), [Codex](guides/codex.md) and [Antigravity](guides/antigravity.md). `rico tool opencode` switches a project to another tool without losing its notes, rules or tickets.

To go further: [how Rico works](../docs/how-it-works.md), or [every command in detail](../docs/commands.md).
