title: Rico pour Codex : une équipe d'agents pour vos tickets
description: Installez Rico dans Codex : onze agents et leurs skills analysent un ticket, le planifient, le codent, le relisent et préparent la pull request. Rien n'est poussé sans votre accord.
nav: Rico pour Codex

# Rico pour Codex

Codex écrit bien du code quand la tâche est claire. Rico apporte ce qui vient avant et après : une analyse du ticket, un plan que vous validez, une revue par un autre agent, des tests, et une pull request qui attend votre accord.

Rico est gratuit et open source (MIT). Codex est l'un de ses trois outils de référence : Rico est construit et vérifié d'abord avec lui.

## Ce que vous obtenez dans Codex

| Dans Codex | Ce que Rico installe |
|---|---|
| Des agents, dans `.codex/agents` | Onze agents, chacun avec un seul métier : `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Des skills, dans `.agents/skills` | Un skill par commande de Rico : `rico-build`, `rico-quick`, `rico-plan`, `rico-review`, `rico-pr`… |

Codex n'a pas de commandes slash personnalisées : chaque commande de Rico est donc installée comme un skill du même nom. Le reste de la documentation écrit `/rico-build` : dans Codex, utilisez le skill `rico-build`.

## Installer

Il vous faut Codex, Node, Python 3.9 ou plus récent et git, sous macOS, Linux ou Windows.

Dans le dépôt git de votre projet :

```sh
npx rico-agent install
```

Les autres commandes `rico` de cette page se lancent de la même façon, sous la forme `npx rico-agent <commande>`. Pour taper `rico <commande>` à la place, installez-le une fois : `npm install -g rico-agent`.

Choisissez Codex quand Rico demande votre outil d'IA. Rien n'est écrit avant la confirmation finale.

## Votre premier ticket

Ouvrez Codex dans le projet et utilisez ces skills, dans cet ordre :

1. `rico-init`, une fois par projet. Rico lit votre code et note comment le projet fonctionne.
2. `rico-quick`, avec une phrase comme « fix the typo on the login page », pour un premier petit changement.
3. `rico-build`, avec une clé de ticket ou une phrase, pour un ticket complet : analyse, plan, code, revue, tests, pull request.

Perdu ? Le skill `rico-help` dit quoi faire ensuite.

## Ce qu'il faut savoir avec Codex

- **Chaque agent a son modèle.** Rico fixe un modèle GPT de Codex pour chaque niveau de travail : le plus difficile, le code de tous les jours, les tâches rapides. `rico install` montre le tableau avant d'installer, et `rico models choose` le change.
- **La lecture seule est une consigne, pas un verrou.** Dans Codex, un agent comme le relecteur reçoit la consigne de ne pas écrire, mais rien dans l'outil ne lui en retire la possibilité. Gardez les demandes de confirmation de Codex activées.
- **Codex lui-même peut demander avant un push.** `rico guard` écrit un fichier de règles à lui, `~/.codex/rules/rico.rules` : avant un `git push` ou une pull request, c'est Codex qui vous pose la question, quoi que le modèle ait décidé. Ce fichier vaut pour tous vos projets : Rico ne l'écrit donc qu'avec votre accord explicite. Voir [Demander avant un push](../docs/cli.md#demander-avant-un-push).
- **Votre dépôt reste propre.** Les fichiers de Rico sont dans `~/.rico/`. Votre dépôt ne reçoit que des liens, masqués pour git sur votre machine.

## Ce que Rico ne fait pas

- Il ne remplace pas Codex et n'appelle lui-même aucun modèle : les agents tournent dans votre session Codex, avec votre abonnement.
- Il ne commite, ne pousse et n'ouvre jamais de pull request tout seul. Chacune de ces actions attend votre « Valider ».
- Il n'installe pas Codex, ne se connecte pas à votre place et ne garde aucun jeton.

## Utiliser aussi un autre outil

Les mêmes agents s'installent aussi dans [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) et [Antigravity](guides/antigravity.md). `rico tool claude` fait passer un projet à un autre outil sans perdre ses notes, ses règles ni ses tickets.

Pour aller plus loin : [comment Rico fonctionne](../docs/how-it-works.md), [toutes les commandes en détail](../docs/commands.md), ou [le Spec Driven Development avec des agents IA](guides/spec-driven-development.md).
