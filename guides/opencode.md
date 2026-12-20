title: Rico for OpenCode: agents and commands for your tickets
description: Install Rico in OpenCode: eleven agents and slash commands that analyze a ticket, plan it, code it, review it and prepare the pull request, on the models of your own providers.
nav: Rico for OpenCode

# Rico for OpenCode

OpenCode gives you agents, commands and the choice of your models. Rico gives them a job: a team of eleven agents that take a ticket from the analysis to the pull request, and stop to ask you at each step that matters.

Rico is free and open source (MIT). OpenCode is one of its three reference tools: Rico is built and checked against it first.

## What you get in OpenCode

| In OpenCode | What Rico installs |
|---|---|
| Agents, in `.opencode/agents` | Eleven agents, each with one job: `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Commands, in `.opencode/commands` | `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… |
| Skills, in `.opencode/skills` | The procedure behind each command |

Everything is named `rico-<name>`, so nothing takes the name of a command or an agent you already have.

## Install

You need OpenCode, Node, Python 3.9 or later and git, on macOS, Linux or Windows.

In the git repository of your project:

```sh
npx rico-agent install
```

The other `rico` commands of this page run the same way, as `npx rico-agent <command>`. To type `rico <command>` instead, install it once: `npm install -g rico-agent`.

Choose OpenCode when Rico asks for your AI tool. Nothing is written before the final confirmation.

## Your models, your providers

OpenCode has no models of its own: they come from the providers you set up. So `rico install` asks which one is behind your OpenCode.

| Your answer | What the agents use |
|---|---|
| Claude, GPT, Gemini, GitHub Copilot, DeepSeek, Mistral, Grok or OpenRouter | Rico proposes a model of that provider for each level of work: the hardest work, everyday code, quick tasks. You keep it, pick another, or type yours. |
| Another provider | You name the model of each level yourself, as `provider/model`. |
| The model of your session | No model is set: each agent runs on the model you are using. This is the default, and it always works. |

Change your mind later with `rico models choose`, or switch every agent to another provider at once with `rico provider gpt`.

## Your first ticket

Open OpenCode in the project and type:

1. `/rico-init`, once per project. Rico reads your code and writes down how the project works.
2. `/rico-quick fix the typo on the login page`, for a first small change.
3. `/rico-build PROJ-123`, for a full ticket: analysis, plan, code, review, tests, pull request.

Lost? `/rico-help` says what to do next.

## What makes it fit OpenCode

- **The reviewer cannot write.** The agents that must only read are installed with OpenCode permissions that refuse edits. After a review, `git status` shows no change.
- **OpenCode itself asks before a push.** `rico guard` adds permission rules to your `opencode.json`, next to yours and after a backup: before a `git push` or a pull request, OpenCode asks you, whatever the model decided. That file covers all your projects, so Rico writes it only on your explicit yes. See [Ask before a push](../docs/cli.md#ask-before-a-push).
- **A shared `.opencode` folder is respected.** If your `.opencode` is a link to a folder you share between projects, Rico asks before adding its links there, and replaces none of your files.
- **Your repository stays clean.** Rico's files live in `~/.rico/`. Your repository only gets links in `.opencode/`, hidden from git on your machine.

## What Rico does not do

- It does not replace OpenCode, and it does not call any model itself: the agents run in your OpenCode session, with your providers and your keys.
- It never commits, pushes or opens a pull request on its own. Each of these waits for your "Validate".
- It does not install OpenCode, log in for you or keep a token.

## Use another tool too

The same agents and commands also install in [Claude Code](guides/claude-code.md), [Codex](guides/codex.md) and [Antigravity](guides/antigravity.md). `rico tool claude` switches a project to another tool without losing its notes, rules or tickets.

To go further: [how Rico works](../docs/how-it-works.md), [every command in detail](../docs/commands.md), or [Spec Driven Development with AI agents](guides/spec-driven-development.md).
