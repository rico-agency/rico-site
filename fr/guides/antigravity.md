title: Rico pour Antigravity : des skills d'agents pour vos tickets
description: Installez Rico dans Antigravity : des skills qui analysent un ticket, le planifient, le codent, le relisent et préparent la pull request. Écrit d'après la documentation, pas encore essayé.
nav: Rico pour Antigravity

# Rico pour Antigravity

Antigravity fait tourner des agents qui planifient et codent seuls. Rico leur donne une façon de travailler que vous contrôlez : une analyse du ticket, un plan que vous validez, une revue, des tests, et une pull request qui attend votre accord.

Rico est gratuit et open source (MIT).

## Où en est Rico avec Antigravity

À savoir avant d'installer : les outils de référence de Rico sont Claude Code, OpenCode et Codex. Ses fichiers pour Antigravity sont écrits d'après la documentation publique d'Antigravity et **n'ont pas encore été essayés dans Antigravity**. Les dossiers, les formats de fichiers et le comportement peuvent ne pas correspondre. La première fois, suivez la [liste de contrôle en cinq points](../docs/ai-tools.md#premi-re-utilisation-dans-un-outil-d-ia), et [signalez](https://github.com/rico-agency/rico-agent/issues) ce qui ne correspond pas : c'est le moyen le plus rapide de faire d'Antigravity un outil de référence.

## Ce que vous obtenez dans Antigravity

Antigravity a des skills, mais pas d'agents ni de commandes personnalisés du type que Rico utilise ailleurs. Rico installe donc tout sous forme de skills, dans `.agents/skills` :

| Ce que Rico a | Dans Antigravity |
|---|---|
| Ses commandes : `/rico-build`, `/rico-quick`, `/rico-plan`, `/rico-review`, `/rico-pr`… | Un skill par commande, du même nom : `rico-build`, `rico-quick`… |
| Ses onze agents : analyst, architect, dev, reviewer, qa… | Un skill par rôle : `rico-role-analyst`, `rico-role-reviewer`… |

Le reste de la documentation écrit `/rico-build` : dans Antigravity, utilisez le skill `rico-build`.

## Installer

Il vous faut Antigravity, Node, Python 3.9 ou plus récent et git, sous macOS, Linux ou Windows.

Dans le dépôt git de votre projet :

```sh
npx rico-agent install
```

Les autres commandes `rico` de cette page se lancent de la même façon, sous la forme `npx rico-agent <commande>`. Pour taper `rico <commande>` à la place, installez-le une fois : `npm install -g rico-agent`.

Choisissez Antigravity quand Rico demande votre outil d'IA. Rico vous prévient qu'il n'a pas encore été essayé. Rien n'est écrit avant la confirmation finale.

## Votre premier ticket

Ouvrez Antigravity dans le projet et utilisez ces skills, dans cet ordre :

1. `rico-init`, une fois par projet. Rico lit votre code et note comment le projet fonctionne.
2. `rico-quick`, avec une phrase comme « fix the typo on the login page », pour un premier petit changement.
3. `rico-build`, avec une clé de ticket ou une phrase, pour un ticket complet : analyse, plan, code, revue, tests, pull request.

Perdu ? Le skill `rico-help` dit quoi faire ensuite.

## Ce qu'il faut savoir avec Antigravity

- **Un seul modèle pour tous les rôles.** Antigravity n'a pas de modèle par agent : chaque rôle est un skill et tourne sur le modèle de votre session.
- **La lecture seule est une consigne, pas un verrou.** Un rôle comme le relecteur reçoit la consigne de ne pas écrire, mais rien dans l'outil ne lui en retire la possibilité. Gardez les demandes de confirmation d'Antigravity activées.
- **Demander avant un push.** `rico guard` peut ajouter des règles de permission dans `~/.gemini/antigravity-cli/settings.json`, à côté des vôtres et après une sauvegarde, pour que l'outil vous pose la question avant un `git push` ou une pull request. Ce fichier vaut pour tous vos projets : Rico ne l'écrit donc qu'avec votre accord explicite. Voir [Demander avant un push](../docs/cli.md#demander-avant-un-push).
- **Votre dépôt reste propre.** Les fichiers de Rico sont dans `~/.rico/`. Votre dépôt ne reçoit que des liens dans `.agents/`, masqués pour git sur votre machine.

## Ce que Rico ne fait pas

- Il ne remplace pas Antigravity et n'appelle lui-même aucun modèle : les skills tournent dans votre session Antigravity.
- Il ne commite, ne pousse et n'ouvre jamais de pull request tout seul. Chacune de ces actions attend votre « Valider ».
- Il n'installe pas Antigravity, ne se connecte pas à votre place et ne garde aucun jeton.

## Utiliser aussi un autre outil

Le même travail s'installe aussi dans [Claude Code](guides/claude-code.md), [OpenCode](guides/opencode.md) et [Codex](guides/codex.md), les trois outils avec lesquels Rico est vérifié. `rico tool claude` fait passer un projet à un autre outil sans perdre ses notes, ses règles ni ses tickets.

Pour aller plus loin : [comment Rico fonctionne](../docs/how-it-works.md), [toutes les commandes en détail](../docs/commands.md), ou [le Spec Driven Development avec des agents IA](guides/spec-driven-development.md).
