title: Rico for Codex: a team of agents for your tickets
description: Install Rico in Codex: eleven agents and their skills analyze a ticket, plan it, code it, review it and prepare the pull request. Nothing is pushed without your yes.
nav: Rico for Codex

# Rico for Codex

Codex writes code well when the task is clear. Rico brings what comes before and after: an analysis of the ticket, a plan you validate, a review by another agent, tests, and a pull request that waits for your yes.

Rico is free and open source (MIT). Codex is one of its three reference tools: Rico is built and checked against it first.

## What you get in Codex

| In Codex | What Rico installs |
|---|---|
| Agents, in `.codex/agents` | Eleven agents, each with one job: `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Skills, in `.agents/skills` | One skill per command of Rico: `rico-build`, `rico-quick`, `rico-plan`, `rico-review`, `rico-pr`… |

Codex has no custom slash commands, so each command of Rico is installed as a skill of the same name. The rest of the documentation writes `/rico-build`: in Codex, use the skill `rico-build`.

## Install

You need Codex, Node, Python 3.9 or later and git, on macOS, Linux or Windows.

In the git repository of your project:

```sh
npx rico-agent install
```

The other `rico` commands of this page run the same way, as `npx rico-agent <command>`. To type `rico <command>` instead, install it once: `npm install -g rico-agent`.

Choose Codex when Rico asks for your AI tool. Nothing is written before the final confirmation.

## Your first ticket

Open Codex in the project and use these skills, in this order:

1. `rico-init`, once per project. Rico reads your code and writes down how the project works.
2. `rico-quick`, with a sentence such as "fix the typo on the login page", for a first small change.
3. `rico-build`, with a ticket key or a sentence, for a full ticket: analysis, plan, code, review, tests, pull request.

Lost? The skill `rico-help` says what to do next.

## What to know with Codex

- **Each agent has its model.** Rico sets a GPT model of Codex for each level of work: the hardest work, everyday code, quick tasks. `rico install` shows the table before installing, and `rico models choose` changes it.
- **Read-only is an instruction, not a lock.** In Codex, an agent such as the reviewer is told not to write, but nothing in the tool removes its ability to. Keep Codex's own confirmation prompts on.
- **Codex itself can ask before a push.** `rico guard` writes a rules file of its own, `~/.codex/rules/rico.rules`: before a `git push` or a pull request, Codex asks you, whatever the model decided. That file covers all your projects, so Rico writes it only on your explicit yes. See [Ask before a push](../docs/cli.md#ask-before-a-push).
- **Your repository stays clean.** Rico's files live in `~/.rico/`. Your repository only gets links, hidden from git on your machine.

## What Rico does not do

- It does not replace Codex, and it does not call any model itself: the agents run in your Codex session, on your plan.
- It never commits, pushes or opens a pull request on its own. Each of these waits for your "Validate".
- It does not install Codex, log in for you or keep a token.

## Use another tool too

The same agents also install in [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) and [Antigravity](guides/antigravity.md). `rico tool claude` switches a project to another tool without losing its notes, rules or tickets.

To go further: [how Rico works](../docs/how-it-works.md), [every command in detail](../docs/commands.md), or [Spec Driven Development with AI agents](guides/spec-driven-development.md).
