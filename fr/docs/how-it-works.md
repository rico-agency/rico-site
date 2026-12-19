# Comment Rico fonctionne

Vous n'avez pas besoin de cette page pour utiliser Rico. Elle explique où se trouvent les fichiers et pourquoi votre dépôt reste propre.

## L'idée

- **Écrits une seule fois.** Les agents et les commandes sont du simple Markdown, dans un format neutre qui ne nomme aucun outil d'IA ni aucun projet.
- **Construits pour chaque outil.** `rico install` et `rico update` les transforment en fichiers attendus par chaque outil d'IA.
- **Gardés hors de votre dépôt.** Tout vit dans `~/.rico/`. Votre dépôt reçoit des liens, masqués pour git sur votre machine.
- **Votre projet est décrit une seule fois.** Les agents ne savent rien de votre projet : ils lisent une fiche projet que `/rico-init` remplit.

## Trois endroits

**1. Rico lui-même** : ce que vous avez installé.

```
rico                 the launcher of the command
rico_cli/            the code of the command
src/agents/          the eleven agents
src/skills/          one folder per command: its procedure
src/commands/        the entry of each command
src/modes/sdd.md     what Spec Driven Development adds
config/              the catalogs: AI tools, models, integrations
templates/project/   the files of a new project folder
contracts/           the files the agents share
```

**2. Votre dossier de projet** : `~/.rico/<project>/`, hors de git.

```
PROJECT.md           the project sheet: parts of the code, commands, conventions
ARCHITECTURE.md      the decisions to respect (in your repository in Spec Driven Development)
AGENTS.md            your team rules
INTEGRATIONS.md      your code host, ticket tool and design tool
rules/  memory/      rules per part of the code (in your repository in Spec Driven Development), lessons from past tickets
agents/              your own agents, for example one per part of the code
extensions/          your own rules for Rico's agents and commands
tickets/<KEY>/       the working files of each ticket
discovery/<topic>/   briefs, epics, stories
dist/                generated: every agent and command, per AI tool
```

**3. Votre dépôt** : des liens seulement.

```
.rico                                → ~/.rico/<project>
.claude/agents/rico-dev.md           → ~/.rico/<project>/dist/claude/agents/rico-dev.md
… one link per file, in the folders of each AI tool you chose
```

Chacun d'eux est listé dans `.git/info/exclude`, un fichier de git qui reste sur votre machine. Rien n'est ajouté à votre `.gitignore`, et `git status` ne change pas. En Spec Driven Development, les specs, `ARCHITECTURE.md` et `rules/` sont la seule exception : ce sont de vrais fichiers dans votre dépôt, dans un seul dossier, commités après votre validation.

Ce que contient chaque fichier de travail et qui l'écrit : [contrats](../contracts/README.md).

## Un agent, dans le format neutre

```markdown
---
name: reviewer
description: "Code review. Never modifies the code."
icon: 👓                # the penguin's accessory, shown in the terminal
color: red              # red | blue | green | yellow | purple | orange | pink | cyan
tier: strong            # strong | standard | fast: turned into a model per AI tool
effort: high            # optional: low | medium | high
readonly: true          # may not write
writes: [.rico/pr/**]   # except in these folders
---
The prompt, in plain words.
```

À partir de ce seul fichier, Rico construit l'agent pour chaque outil d'IA que vous avez choisi : le bon dossier, le bon format, le modèle de cet outil pour le niveau demandé, et la façon propre à l'outil d'interdire l'écriture. Voir [Outils d'IA](ai-tools.md).

Vos propres agents utilisent le même format, dans `~/.rico/<project>/agents/`. Quand l'un de vos agents couvre une partie du code, c'est lui qui code à cet endroit, à la place du `dev` général.

### Un agent à vous qui suit le flux de travail

Donnez-lui un rôle, et n'écrivez que ce qui lui est propre :

```markdown
---
name: dev-front
description: "Codes a step of the plan in the front end (React, TypeScript)."
role: dev
---
You are the dev of the front end: `apps/web`, React 19 and TypeScript.
State lives in the stores of `src/stores`; never edit `src/api/generated`.
```

À chaque construction, Rico ajoute à cet agent les règles que suit tout `dev` : lire la fiche du projet et le plan, ne toucher que les fichiers prévus, s'arrêter sur un comportement que personne n'a décrit, lancer les vérifications, ne jamais commiter. Quand ces règles changent dans une nouvelle version de Rico, `rico update` les apporte aussi à votre agent. Les règles que vous avez écrites pour le rôle avec `rico extend dev` lui parviennent aussi, avant les siennes (`rico extend dev-front`), qui l'emportent. Un rôle peut être n'importe quel agent de Rico (`dev`, `reviewer`, `qa`…), et un agent qui joue un rôle en lecture seule est en lecture seule, quoi que dise son propre en-tête.

`rico install` et `rico update` vérifient aussi vos agents et disent ce qui ne va pas, sans s'arrêter : un en-tête illisible, un rôle qui n'existe pas, un agent `dev-<zone>` sans rôle, un agent de code que la fiche du projet ne nomme jamais (aucune commande ne l'appellerait), ou un agent qui prend le nom d'un agent de Rico et cesse donc de suivre ses mises à jour.

## Les badges

Chaque agent a un badge : le pingouin et son accessoire, par exemple `🐧🔍 rico-analyst`. La session l'affiche avant de lancer un agent, et l'agent commence sa réponse par ce badge : vous voyez donc toujours qui travaille. Claude Code et OpenCode affichent aussi la couleur de l'agent.

---

Retour au [README](../README.md).
