title: Rico pour OpenCode : des agents et des commandes pour vos tickets
description: Installez Rico dans OpenCode : onze agents et des commandes slash qui analysent un ticket, le planifient, le codent, le relisent et préparent la pull request, avec les modèles de vos propres fournisseurs.
nav: Rico pour OpenCode

# Rico pour OpenCode

OpenCode vous donne des agents, des commandes et le choix de vos modèles. Rico leur donne un métier : une équipe de onze agents qui mène un ticket de l'analyse à la pull request, et s'arrête pour vous demander à chaque étape qui compte.

Rico est gratuit et open source (MIT). OpenCode est l'un de ses trois outils de référence : Rico est construit et vérifié d'abord avec lui.

## Ce que vous obtenez dans OpenCode

| Dans OpenCode | Ce que Rico installe |
|---|---|
| Des agents, dans `.opencode/agents` | Onze agents, chacun avec un seul métier : `rico-analyst`, `rico-architect`, `rico-dev`, `rico-reviewer`, `rico-qa`… |
| Des commandes, dans `.opencode/commands` | `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… |
| Des skills, dans `.opencode/skills` | La procédure derrière chaque commande |

Tout est nommé `rico-<name>` : rien ne prend le nom d'une commande ou d'un agent que vous avez déjà.

## Installer

Il vous faut OpenCode, Node, Python 3.9 ou plus récent et git, sous macOS, Linux ou Windows.

Dans le dépôt git de votre projet :

```sh
npx rico-agent install
```

Les autres commandes `rico` de cette page se lancent de la même façon, sous la forme `npx rico-agent <commande>`. Pour taper `rico <commande>` à la place, installez-le une fois : `npm install -g rico-agent`.

Choisissez OpenCode quand Rico demande votre outil d'IA. Rien n'est écrit avant la confirmation finale.

## Vos modèles, vos fournisseurs

OpenCode n'a pas de modèles à lui : ils viennent des fournisseurs que vous avez configurés. `rico install` demande donc lequel est derrière votre OpenCode.

| Votre réponse | Ce que les agents utilisent |
|---|---|
| Claude, GPT, Gemini, GitHub Copilot, DeepSeek, Mistral, Grok ou OpenRouter | Rico propose un modèle de ce fournisseur pour chaque niveau de travail : le plus difficile, le code de tous les jours, les tâches rapides. Vous le gardez, en choisissez un autre, ou tapez le vôtre. |
| Un autre fournisseur | Vous nommez vous-même le modèle de chaque niveau, sous la forme `provider/model`. |
| Le modèle de votre session | Aucun modèle n'est fixé : chaque agent tourne sur le modèle que vous utilisez. C'est le choix par défaut, et il fonctionne toujours. |

Changez d'avis plus tard avec `rico models choose`, ou passez tous les agents à un autre fournisseur d'un coup avec `rico provider gpt`.

## Votre premier ticket

Ouvrez OpenCode dans le projet et tapez :

1. `/rico-init`, une fois par projet. Rico lit votre code et note comment le projet fonctionne.
2. `/rico-quick fix the typo on the login page`, pour un premier petit changement.
3. `/rico-build PROJ-123`, pour un ticket complet : analyse, plan, code, revue, tests, pull request.

Perdu ? `/rico-help` dit quoi faire ensuite.

## Ce qui le rend adapté à OpenCode

- **Le relecteur ne peut pas écrire.** Les agents qui doivent seulement lire sont installés avec des permissions OpenCode qui refusent les modifications. Après une revue, `git status` ne montre aucun changement.
- **OpenCode lui-même demande avant un push.** `rico guard` ajoute des règles de permission dans votre `opencode.json`, à côté des vôtres et après une sauvegarde : avant un `git push` ou une pull request, c'est OpenCode qui vous pose la question, quoi que le modèle ait décidé. Ce fichier vaut pour tous vos projets : Rico ne l'écrit donc qu'avec votre accord explicite. Voir [Demander avant un push](../docs/cli.md#demander-avant-un-push).
- **Un dossier `.opencode` partagé est respecté.** Si votre `.opencode` est un lien vers un dossier que vous partagez entre projets, Rico demande avant d'y ajouter ses liens, et ne remplace aucun de vos fichiers.
- **Votre dépôt reste propre.** Les fichiers de Rico sont dans `~/.rico/`. Votre dépôt ne reçoit que des liens dans `.opencode/`, masqués pour git sur votre machine.

## Ce que Rico ne fait pas

- Il ne remplace pas OpenCode et n'appelle lui-même aucun modèle : les agents tournent dans votre session OpenCode, avec vos fournisseurs et vos clés.
- Il ne commite, ne pousse et n'ouvre jamais de pull request tout seul. Chacune de ces actions attend votre « Valider ».
- Il n'installe pas OpenCode, ne se connecte pas à votre place et ne garde aucun jeton.

## Utiliser aussi un autre outil

Les mêmes agents et les mêmes commandes s'installent aussi dans [Claude Code](guides/claude-code.md), [Codex](guides/codex.md) et [Antigravity](guides/antigravity.md). `rico tool claude` fait passer un projet à un autre outil sans perdre ses notes, ses règles ni ses tickets.

Pour aller plus loin : [comment Rico fonctionne](../docs/how-it-works.md), [toutes les commandes en détail](../docs/commands.md), ou [le Spec Driven Development avec des agents IA](guides/spec-driven-development.md).
