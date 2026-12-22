title: Rico pour Claude Code : une équipe d'agents pour vos tickets
description: Installez Rico dans Claude Code : onze sous-agents et des commandes slash qui analysent un ticket, le planifient, le codent, le relisent et préparent la pull request. Vous validez chaque arrêt.
nav: Rico pour Claude Code

# Rico pour Claude Code

Claude Code sait déjà écrire du code. Ce qu'il ne vous donne pas, c'est une façon de travailler : qui analyse le ticket, qui planifie, qui relit, et où le travail s'arrête pour vous demander. Rico ajoute cela. Il installe une équipe de sous-agents et des commandes slash dans Claude Code, et vous gardez le dernier mot à chaque arrêt.

Rico est gratuit et open source (MIT). Claude Code est l'un de ses trois outils de référence : Rico est construit et vérifié d'abord avec lui.

## Ce que vous obtenez dans Claude Code

| Dans Claude Code | Ce que Rico installe |
|---|---|
| Des sous-agents, dans `.claude/agents` | Onze agents, chacun avec un seul métier : `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Des commandes slash, dans `.claude/commands` | `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… |
| Des skills, dans `.claude/skills` | La procédure derrière chaque commande |

Tout est nommé `rico-<name>` : rien ne prend le nom d'une commande que Claude Code possède déjà, comme `/review`.

## Installer

Il vous faut Claude Code, Node, Python 3.9 ou plus récent et git, sous macOS, Linux ou Windows.

Dans le dépôt git de votre projet :

```sh
npx rico-agent install
```

Les autres commandes `rico` de cette page se lancent de la même façon, sous la forme `npx rico-agent <commande>`. Pour taper `rico <commande>` à la place, installez-le une fois : `npm install -g rico-agent`.

Choisissez Claude Code quand Rico demande votre outil d'IA. Appuyez sur Entrée pour garder les autres choix par défaut. Rien n'est écrit avant la confirmation finale.

## Votre premier ticket

Ouvrez Claude Code dans le projet et tapez :

1. `/rico-init`, une fois par projet. Rico lit votre code et note comment le projet fonctionne : ses parties, ses commandes, ses conventions.
2. `/rico-quick fix the typo on the login page`, pour un premier petit changement : un plan court, le code, une revue.
3. `/rico-build PROJ-123`, pour un ticket complet : analyse, plan, code, revue, tests, pull request.

Un ticket peut être une clé Jira, Linear ou GitHub issues, ou une simple phrase. Perdu ? `/rico-help` dit quoi faire ensuite.

## Ce qui le rend adapté à Claude Code

- **Chaque agent a son modèle.** Par défaut, le travail le plus difficile (analyse, architecture, revue) va à Opus et le code de tous les jours à Sonnet. `rico install` montre le tableau avant d'installer, et `rico models choose` le change.
- **Le relecteur ne peut pas écrire.** Les agents qui doivent seulement lire, comme `rico-reviewer`, sont installés sans les outils qui écrivent des fichiers. Après une revue, `git status` ne montre aucun changement.
- **Claude Code lui-même demande avant un push.** `rico guard` ajoute des règles de permission dans `.claude/settings.local.json`, pour ce projet seulement : avant un `git push` ou une pull request, c'est Claude Code qui vous pose la question, quoi que le modèle ait décidé. Voir [Demander avant un push](../docs/cli.md#demander-avant-un-push).
- **Il ne peut pas réécrire vos tests en douce.** Une fois que vous validez les tests attendus, `rico expect lock` les met en lecture seule et ajoute des règles pour que Claude Code refuse de les modifier. Ces règles suivent sa documentation et ne sont pas encore vérifiées en conditions réelles. Voir [Verrouiller les tests attendus](../docs/cli.md#verrouiller-les-tests-attendus).
- **Votre dépôt reste propre.** Les fichiers de Rico sont dans `~/.rico/`. Votre dépôt ne reçoit que des liens dans `.claude/`, masqués pour git sur votre machine : `git status` ne change pas et votre équipe ne voit rien.

## Ce que Rico ne fait pas

- Il ne remplace pas Claude Code et n'appelle lui-même aucun modèle : les agents tournent dans votre session Claude Code, avec votre abonnement.
- Il ne commite, ne pousse et n'ouvre jamais de pull request tout seul. Chacune de ces actions attend votre « Valider ».
- Il n'installe pas Claude Code, ne se connecte pas à votre place et ne garde aucun jeton.

## Utiliser aussi un autre outil

Les mêmes agents et les mêmes commandes s'installent aussi dans [OpenCode](guides/opencode.md), [Codex](guides/codex.md) et [Antigravity](guides/antigravity.md). `rico tool opencode` fait passer un projet à un autre outil sans perdre ses notes, ses règles ni ses tickets.

Pour aller plus loin : [comment Rico fonctionne](../docs/how-it-works.md), ou [toutes les commandes en détail](../docs/commands.md).
